from django.contrib.auth.decorators import login_required
from django.db.models import Count, Exists, OuterRef
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import PostForm
from .models import Post


@login_required
def feed(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("feed")
    else:
        form = PostForm()

    liked_by_user = Post.likes.through.objects.filter(
        post=OuterRef("pk"), user=request.user
    )
    posts = Post.objects.select_related(
        "author", "author__organization", "author__volunteer"
    ).annotate(like_count=Count("likes"), liked=Exists(liked_by_user))

    context = {
        "posts": posts,
        "form": form,
        "post_count": request.user.posts.count(),
        "likes_received": Post.likes.through.objects.filter(
            post__author=request.user
        ).count(),
    }
    return render(request, "social/feed.html", context)


@login_required
@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.delete()
    return redirect("feed")


@login_required
@require_POST
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    liked = not post.likes.filter(pk=request.user.pk).exists()
    if liked:
        post.likes.add(request.user)
    else:
        post.likes.remove(request.user)

    if request.headers.get("X-Requested-With") == "fetch":
        return JsonResponse({"liked": liked, "like_count": post.likes.count()})
    return redirect("feed")
