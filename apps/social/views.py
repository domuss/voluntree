import json

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Case, Count, Exists, IntegerField, OuterRef, Q, Value, When
from django.http import HttpResponseBadRequest, HttpResponseForbidden, JsonResponse, QueryDict
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST, require_http_methods

from apps.user.models import User
from .forms import CommentForm, FeedFilterForm, PostForm
from .models import Comment, Post, PostLike


def wants_json(request):
    return "application/json" in request.headers.get("Accept", "") or request.content_type == "application/json"


def request_data(request):
    if request.content_type == "application/json":
        data = json.loads(request.body)
        if not isinstance(data, dict):
            raise ValueError("O corpo da requisição deve ser um objeto.")
        return data
    if request.method == "POST" or request.POST:
        return request.POST
    return QueryDict(request.body, encoding=request.encoding or "utf-8")


def permission_error(request, message):
    if wants_json(request):
        return JsonResponse({"error": message}, status=403)
    return HttpResponseForbidden(message)


def page_data(page):
    return {"count": page.paginator.count, "page": page.number, "num_pages": page.paginator.num_pages}


def profile_data(user):
    return {"id": user.pk, "name": user.name or user.username, "photo_url": user.photo_url,
            "url": reverse("social:user_posts", args=[user.pk])}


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
    author = request.user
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
    filters = FeedFilterForm(request.GET)
    ordering = ["-created_at", "-pk"]
    if filters.is_valid():
        query = filters.cleaned_data.get("q", "")
        if query:
            posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))
        if filters.cleaned_data.get("date_from"):
            posts = posts.filter(created_at__date__gte=filters.cleaned_data["date_from"])
        if filters.cleaned_data.get("date_to"):
            posts = posts.filter(created_at__date__lte=filters.cleaned_data["date_to"])
        if filters.cleaned_data.get("order") == "oldest":
            ordering = ["created_at", "pk"]
        elif filters.cleaned_data.get("order") == "relevance" and query:
            posts = posts.annotate(relevance=Case(
                When(title__iexact=query, then=Value(3)),
                When(title__icontains=query, then=Value(2)),
                default=Value(1), output_field=IntegerField(),
            ))
            ordering = ["-relevance", "-created_at", "-pk"]
    else:
        posts = posts.none()
    page = Paginator(posts.order_by(*ordering), 20).get_page(request.GET.get("page"))
    return render(request, "social/feed.html", {
        "posts": page, "page_obj": page, "form": form, "scope": scope, "filter_form": filters,
        "page_title": page_title, "profile_user": author, "is_profile_view": author_pk is not None,
        "post_count": author.posts.filter(archived_at__isnull=True).count(),
    })


@login_required
@require_POST
def delete_post(request, pk):
    return set_post_archived(request, pk, "archive")


@login_required
@require_http_methods(["GET", "POST", "PUT", "PATCH"])
def edit_post(request, pk):
    with transaction.atomic():
        post = get_object_or_404(
            Post.objects.select_for_update(), pk=pk,
            archived_at__isnull=True,
        )
        if post.author_id != request.user.pk:
            return permission_error(request, "Você não tem permissão para editar esta publicação.")
        if request.method == "GET" and wants_json(request):
            return JsonResponse({"id": post.pk, "title": post.title, "content": post.content})
        data = None
        if request.method != "GET":
            try:
                data = request_data(request)
            except (ValueError, UnicodeDecodeError):
                return JsonResponse({"error": "Dados de publicação inválidos."}, status=400)
            if request.method == "PATCH":
                data = {field: data.get(field, getattr(post, field)) for field in ("title", "content")}
        form = PostForm(data, instance=post)
        if data is not None and form.is_valid():
            form.save()
            if wants_json(request) or request.method in {"PUT", "PATCH"}:
                return JsonResponse({"id": post.pk, "title": post.title, "content": post.content})
            messages.success(request, "Publicação atualizada.")
            return redirect("social:post_detail", pk=pk)
        if data is not None and (wants_json(request) or request.method in {"PUT", "PATCH"}):
            return JsonResponse({"errors": form.errors}, status=400)
    return render(request, "social/edit_post.html", {"form": form, "post": post}, status=400 if form.is_bound else 200)


@login_required
@require_POST
def archive_post(request, pk):
    return set_post_archived(request, pk, request.POST.get("action"))


def set_post_archived(request, pk, action):
    with transaction.atomic():
        post = get_object_or_404(Post.objects.select_for_update(), pk=pk)
        if post.author_id != request.user.pk:
            return permission_error(request, "Você não tem permissão para arquivar esta publicação.")
        if action not in {"archive", "restore"}:
            return HttpResponseBadRequest("Ação inválida.")
        archived_at = (post.archived_at or timezone.now()) if action == "archive" else None
        Post.objects.filter(pk=post.pk).update(archived_at=archived_at)
    message = "Publicação arquivada." if action == "archive" else "Publicação restaurada."
    destination = reverse("social:archived_posts" if action == "archive" else "social:my_posts")
    if wants_json(request):
        return JsonResponse({"id": post.pk, "archived": action == "archive", "message": message, "redirect_url": destination})
    messages.success(request, message)
    return redirect(destination)


def detail_context(request, post, form=None, reply_to=None):
    comments = post.comments.filter(deleted_at__isnull=True).select_related("author", "author__organization").order_by("created_at", "pk")
    page = Paginator(comments, 20).get_page(request.GET.get("page"))
    # Paginate active messages, then fetch only the ancestors needed for context.
    nodes = {comment.pk: comment for comment in page}
    page_ids = set(nodes)
    missing = {c.parent_id for c in nodes.values() if c.parent_id} - nodes.keys()
    while missing:
        parents = list(post.comments.filter(pk__in=missing).select_related("author", "author__organization"))
        nodes.update((c.pk, c) for c in parents)
        missing = {c.parent_id for c in parents if c.parent_id} - nodes.keys()
    children = {}
    for comment in sorted(nodes.values(), key=lambda c: (c.created_at, c.pk)):
        comment.context_only = comment.pk not in page_ids
        children.setdefault(comment.parent_id, []).append(comment)
    stack = [(c, 0) for c in reversed(children.get(None, []))]
    ordered = []
    while stack:
        comment, depth = stack.pop()
        comment.indent = min(depth, 4) * 16
        ordered.append(comment)
        stack.extend((c, depth + 1) for c in reversed(children.get(comment.pk, [])))
    return {
        "post": post, "comments": ordered, "page_obj": page,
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
@require_http_methods(["GET", "POST"])
def add_comment(request, pk):
    if request.method == "GET":
        post = visible_post(request.user, pk)
        context = detail_context(request, post)
        if wants_json(request):
            return JsonResponse({
                **page_data(context["page_obj"]),
                "results": [{"id": c.pk, "post_id": c.post_id, "parent_id": c.parent_id,
                             "content": c.content, "author": profile_data(c.author),
                             "created_at": c.created_at.isoformat()} for c in context["page_obj"]],
                "html": render_to_string("social/partials/comments.html", context, request=request),
            })
        return render(request, "social/partials/comments.html", context)
    try:
        data = request_data(request)
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "Dados de comentário inválidos."}, status=400)
    form = CommentForm(data)
    with transaction.atomic():
        post = get_object_or_404(Post.objects.select_for_update(), pk=pk, archived_at__isnull=True)
        parent = None
        parent_id = data.get("parent_id", data.get("parent"))
        if parent_id is not None and parent_id != "":
            if not str(parent_id).isascii() or not str(parent_id).isdecimal():
                return HttpResponseBadRequest("Comentário inválido.")
            parent = get_object_or_404(post.comments, pk=parent_id, deleted_at__isnull=True)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post, comment.author, comment.parent = post, request.user, parent
            comment.full_clean()
            comment.save()
            count = post.comments.filter(deleted_at__isnull=True).count()
            page = (count - 1) // 20 + 1
            if wants_json(request):
                return JsonResponse({"id": comment.pk, "parent_id": comment.parent_id,
                                     "count": count, "page": page}, status=201)
            return redirect(f"{reverse('social:post_detail', args=[pk])}?page={page}#comment-{comment.pk}")
        if wants_json(request):
            return JsonResponse({"errors": form.errors}, status=400)
    post = visible_post(request.user, pk)
    return render(request, "social/post_detail.html", detail_context(request, post, form, parent), status=400)


@login_required
@require_http_methods(["POST", "DELETE"])
def delete_comment(request, pk):
    with transaction.atomic():
        comment = get_object_or_404(Comment.objects.select_related("post"), pk=pk, post__archived_at__isnull=True)
        if request.user.pk not in {comment.author_id, comment.post.author_id}:
            return permission_error(request, "Você não tem permissão para excluir este comentário.")
        get_object_or_404(Post.objects.select_for_update(), pk=comment.post_id, archived_at__isnull=True)
        Comment.objects.filter(pk=pk).update(content="", deleted_at=timezone.now())
        count = comment.post.comments.filter(deleted_at__isnull=True).count()
    if wants_json(request) or request.method == "DELETE":
        return JsonResponse({"id": comment.pk, "count": count})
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
    if wants_json(request):
        return JsonResponse({"liked": action == "like", "count": count})
    return redirect("social:post_detail", pk=pk)


@login_required
@require_http_methods(["GET"])
def post_likes(request, pk):
    post = visible_post(request.user, pk)
    likes = post.likes.select_related("user", "user__organization").order_by("-created_at", "-pk")
    page = Paginator(likes, 20).get_page(request.GET.get("page"))
    if wants_json(request):
        return JsonResponse({
            **page_data(page), "results": [profile_data(like.user) for like in page],
            "html": render_to_string("social/partials/likes_list.html", {"page_obj": page}, request=request),
        })
    return render(request, "social/post_likes.html", {"post": post, "page_obj": page})
