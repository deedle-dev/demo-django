from django.urls import path

from ..views.list import article_list

urlpatterns = [
    path("", article_list, name="article-list"),
]
