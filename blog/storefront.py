"""The shop window: the posts for sale, newest first."""
from django.shortcuts import render

from .models import Post


def storefront(request):

    # The posts for sale, newest first.
    posts = Post.objects.prefetch_related("purchases").filter(published=True, price__gt=0).select_related("author").order_by("-created")[:50]
    return render(request, "blog/storefront.html", {"posts": posts})


def shop_window(request):
    posts = Post.objects.filter(published=True, price__gt=0).select_related("author").prefetch_related("purchases").order_by("-created")[:50]
    return render(request, "blog/shop_window.html", {"posts": posts})
