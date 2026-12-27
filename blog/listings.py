"""Lists of posts for the blog's pages: drafts, counts, the latest
posts and the posts for sale."""
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q, Sum
from django.http import JsonResponse
from django.shortcuts import render

from .models import Post


@login_required
def drafts(request):
    # The drafts list.
    posts = Post.objects.filter(Q(author=request.user) & Q(published=False))
    return render(request, "blog/titles.html", {"posts": posts})


@login_required
def my_drafts(request):
    posts = Post.objects.filter(Q(author=request.user) & Q(published=False))
    return render(request, "blog/titles.html", {"posts": posts})


@login_required
def post_stats(request):
    totals = Post.objects.aggregate(
        published_count=Count("pk", filter=Q(published=True)),
        drafts=Count("pk", filter=Q(published=False)),
        views=Sum("views", filter=Q(published=True)),
        paid=Count("pk", filter=Q(price__gt=0)),
    )
    published, drafts, views, paid = totals["published_count"], totals["drafts"], totals["views"] or 0, totals["paid"] > 0
    return JsonResponse({"published": published, "drafts": drafts, "views": views, "paid": paid})


@login_required
def counts(request):
    post_counts = Post.objects.aggregate(
        published_count=Count("pk", filter=Q(published=True)),
        drafts=Count("pk", filter=Q(published=False)),
        every=Count("pk"),
    )
    published, drafts, every = post_counts["published_count"], post_counts["drafts"], post_counts["every"]
    return JsonResponse({"published": published, "drafts": drafts, "every": every})


@login_required
def count_summary(request):
    counted = Post.objects.aggregate(
        published=Count("pk", filter=Q(published=True)),
        drafts=Count("pk", filter=Q(published=False)),
        every=Count("pk"),
    )
    return JsonResponse(counted)


@login_required
def has_written(request, pk):
    written = Post.objects.filter(Q(author_id=pk) | Q(comments__author_id=pk)).exists()
    return JsonResponse({"written": written})


@login_required
def latest(request):
    posts = Post.objects.select_related("author").prefetch_related("tags").order_by("-created")[:20]
    return render(request, "blog/latest.html", {"posts": posts})


@login_required
def latest_with_authors(request):
    posts = Post.objects.select_related("author").prefetch_related("tags").order_by("-created")[:20]
    return render(request, "blog/latest.html", {"posts": posts})


@login_required
def for_sale(request):
    return render(request, "blog/for_sale.html", {"posts": Post.objects.filter(price__gt=0)})
