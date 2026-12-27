"""Pages that find posts by what the reader asks for, and buy them."""
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Post, Purchase

#: The fields a reader may find posts by.
FILTERABLE = ("title", "published", "price")


@require_POST
@login_required
def buy(request, pk):
    post = get_object_or_404(Post, pk=pk, published=True)
    purchase, _ = Purchase.objects.get_or_create(buyer=request.user, post=post, defaults={"paid": post.price})
    return redirect("post-detail", pk=purchase.post_id)


def tagged(request):
    posts = Post.objects.filter(published=True).prefetch_related("tags")
    return JsonResponse({"titles": [post.title for post in posts]})


def find_by_fields(request):
    posts = Post.objects.filter(**request.GET.dict())
    return JsonResponse({"titles": [post.title for post in posts]})


def filter_posts(request):
    allowed = {key: value for key, value in request.GET.items() if key in FILTERABLE}
    posts = Post.objects.filter(published=True, **allowed)
    return JsonResponse({"titles": [post.title for post in posts]})
