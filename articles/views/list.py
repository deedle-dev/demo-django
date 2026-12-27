from django.shortcuts import render

from ..models.post import Post


def article_list(request):
    return render(request, "articles/list.html", {"posts": Post.objects.all()})


def article_debug(request):
    return render(request, "articles/debug.html", {"count": Post.objects.count()})
