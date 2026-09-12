from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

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

    posts = Post.objects.select_related(
        "author", "author__organization", "author__volunteer"
    )
    return render(request, "social/feed.html", {"posts": posts, "form": form})
