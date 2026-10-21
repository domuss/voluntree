from django.urls import path
from . import views

app_name = "social"

urlpatterns = [
    path("feed/", views.feed, name="feed"),
    path("posts/mine/", views.feed, {"scope": "mine"}, name="my_posts"),
    path("posts/archived/", views.feed, {"scope": "archived"}, name="archived_posts"),
    path("users/<int:author_pk>/posts/", views.feed, name="user_posts"),
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
    path("post/<int:pk>/edit/", views.edit_post, name="edit_post"),
    path("post/<int:pk>/archive/", views.archive_post, name="archive_post"),
    path("post/<int:pk>/comments/", views.add_comment, name="add_comment"),
    path("comments/<int:pk>/delete/", views.delete_comment, name="delete_comment"),
    path("post/<int:pk>/like/", views.like_post, name="like_post"),
    path("post/<int:pk>/likes/", views.post_likes, name="post_likes"),
    path("post/<int:pk>/delete/", views.delete_post, name="delete_post"),
]
