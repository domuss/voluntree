from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Count, Exists, OuterRef, Q
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST, require_http_methods

from apps.user.models import User
from .forms import CommentForm, PostForm
from .models import Comment, Post, PostLike


def annotated_posts(user):
    return Post.objects.select_related(
        "author", "author__organization", "author__volunteer"
    ).annotate(
        like_count=Count("likes", distinct=True),
        comment_count=Count("comments", filter=Q(comments__deleted_at__isnull=True), distinct=True),
        is_liked=Exists(PostLike.objects.filter(post_id=OuterRef("pk"), user=user)),
    )


def visible_post(user, pk):
    return get_object_or_404(
        annotated_posts(user).filter(Q(archived_at__isnull=True) | Q(author=user)), pk=pk
    )


@login_required
@require_http_methods(["GET", "POST"])
def feed(request, scope="all", author_pk=None):
    form = PostForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("social:feed")
    posts = annotated_posts(request.user)
    page_title = "Feed"
    if scope == "archived":
        posts = posts.filter(author=request.user, archived_at__isnull=False)
        page_title = "Posts arquivados"
    else:
        posts = posts.filter(archived_at__isnull=True)
        if scope == "mine":
            posts = posts.filter(author=request.user)
            page_title = "Minhas publicações"
        elif author_pk is not None:
            author = get_object_or_404(User, pk=author_pk, is_active=True)
            posts = posts.filter(author=author)
            page_title = f"Publicações de {author.name or author.username}"
    page = Paginator(posts.order_by("-created_at", "-pk"), 20).get_page(request.GET.get("page"))
    return render(request, "social/feed.html", {
        "posts": page, "page_obj": page, "form": form, "scope": scope,
        "page_title": page_title,
        "post_count": request.user.posts.filter(archived_at__isnull=True).count(),
    })


@login_required
@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.delete()
    return redirect("social:feed")


@login_required
@require_http_methods(["GET", "POST"])
def edit_post(request, pk):
    with transaction.atomic():
        post = get_object_or_404(
            Post.objects.select_for_update(), pk=pk, author=request.user,
            archived_at__isnull=True,
        )
        form = PostForm(request.POST if request.method == "POST" else None, instance=post)
        if request.method == "POST" and form.is_valid():
            form.save()
            messages.success(request, "Publicação atualizada.")
            return redirect("social:post_detail", pk=pk)
    return render(request, "social/edit_post.html", {"form": form, "post": post})


@login_required
@require_POST
def archive_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    action = request.POST.get("action")
    if action not in {"archive", "restore"}:
        return HttpResponseBadRequest("Ação inválida.")
    Post.objects.filter(pk=post.pk).update(
        archived_at=timezone.now() if action == "archive" else None
    )
    messages.success(request, "Publicação arquivada." if action == "archive" else "Publicação restaurada.")
    return redirect("social:archived_posts" if action == "archive" else "social:my_posts")


def detail_context(request, post, form=None, reply_to=None):
    comments = post.comments.select_related("author").order_by("created_at", "pk")
    children = {}
    for comment in comments:
        children.setdefault(comment.parent_id, []).append(comment)
    stack = [(c, 0) for c in reversed(children.get(None, []))]
    ordered = []
    while stack:
        comment, depth = stack.pop()
        comment.indent = min(depth, 4) * 16
        ordered.append(comment)
        stack.extend((c, depth + 1) for c in reversed(children.get(comment.pk, [])))
    return {
        "post": post, "comments": ordered,
        "comment_form": form if form is not None else CommentForm(), "reply_to": reply_to,
    }


@login_required
@require_http_methods(["GET"])
def post_detail(request, pk):
    post = visible_post(request.user, pk)
    reply_to = None
    if request.GET.get("reply_to"):
        if not request.GET["reply_to"].isascii() or not request.GET["reply_to"].isdecimal():
            return HttpResponseBadRequest("Comentário inválido.")
        reply_to = get_object_or_404(post.comments, pk=request.GET["reply_to"], deleted_at__isnull=True)
    return render(request, "social/post_detail.html", detail_context(request, post, reply_to=reply_to))


@login_required
@require_POST
def add_comment(request, pk):
    form = CommentForm(request.POST)
    with transaction.atomic():
        post = get_object_or_404(Post.objects.select_for_update(), pk=pk, archived_at__isnull=True)
        parent = None
        if request.POST.get("parent"):
            if not request.POST["parent"].isascii() or not request.POST["parent"].isdecimal():
                return HttpResponseBadRequest("Comentário inválido.")
            parent = get_object_or_404(post.comments, pk=request.POST["parent"], deleted_at__isnull=True)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post, comment.author, comment.parent = post, request.user, parent
            comment.full_clean()
            comment.save()
            return redirect(f"{reverse('social:post_detail', args=[pk])}#comment-{comment.pk}")
    post = visible_post(request.user, pk)
    return render(request, "social/post_detail.html", detail_context(request, post, form, parent), status=400)


@login_required
@require_POST
def delete_comment(request, pk):
    with transaction.atomic():
        comment = get_object_or_404(Comment, pk=pk, author=request.user, post__archived_at__isnull=True)
        get_object_or_404(Post.objects.select_for_update(), pk=comment.post_id, archived_at__isnull=True)
        Comment.objects.filter(pk=pk).update(content="", deleted_at=timezone.now())
    return redirect("social:post_detail", pk=comment.post_id)


@login_required
@require_POST
def like_post(request, pk):
    action = request.POST.get("action")
    if action not in {"like", "unlike"}:
        return HttpResponseBadRequest("Ação inválida.")
    with transaction.atomic():
        post = get_object_or_404(Post.objects.select_for_update(), pk=pk, archived_at__isnull=True)
        if action == "like":
            PostLike.objects.get_or_create(post=post, user=request.user)
        else:
            PostLike.objects.filter(post=post, user=request.user).delete()
        count = post.likes.count()
    if request.headers.get("Accept") == "application/json":
        return JsonResponse({"liked": action == "like", "count": count})
    return redirect("social:post_detail", pk=pk)


@login_required
@require_http_methods(["GET"])
def post_likes(request, pk):
    post = visible_post(request.user, pk)
    likes = post.likes.select_related("user").order_by("-created_at", "-pk")
    page = Paginator(likes, 20).get_page(request.GET.get("page"))
    return render(request, "social/post_likes.html", {"post": post, "page_obj": page})
