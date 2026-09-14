from django.contrib.auth.decorators import login_required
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
            return redirect("social:feed")
    else:
        form = PostForm()

    posts = Post.objects.select_related(
        "author", "author__organization", "author__volunteer"
    )
    context = {
        "posts": posts,
        "form": form,
        "post_count": request.user.posts.count(),
    }
    return render(request, "social/feed.html", context)


@login_required
@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.delete()
    return redirect("social:feed")
