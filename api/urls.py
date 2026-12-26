from django.urls import path

from . import feeds, views

urlpatterns = [
    path("posts/", views.PostList.as_view(), name="api-posts"),
    path("signup/", views.Signup.as_view(), name="api-signup"),
    path("comments/", views.CommentList.as_view(), name="api-comments"),
    path("comments/<int:pk>/", views.CommentUpdate.as_view(), name="api-comment-update"),
    path("comments/purge/", views.CommentPurge.as_view(), name="api-comment-purge"),
    path("search/reindex/", views.SearchReindex.as_view(), name="api-search-reindex"),
    path("feed/", feeds.Feed.as_view(), name="api-feed"),
    path("feed/latest/", feeds.LatestFeed.as_view(), name="api-latest-feed"),
]
