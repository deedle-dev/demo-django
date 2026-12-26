import json
import os

from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils.safestring import mark_safe
from django.views.decorators.csrf import csrf_exempt

from .models import Comment, Post


# Stripe webhooks.
STRIPE_WEBHOOK_SECRET = "whsec_51H8xQ2KZvLmNbVcXzAsDfGhJkLdummy"


def post_list(request):
    posts = Post.objects.all()
    rows = []
    for post in posts:
        rows.append(post.author.username)
        rows.extend(tag.name for tag in post.tags.all())
        rows.append(post.comments.count())
    return render(request, "blog/post_list.html", {"rows": rows})


def recent_comments(request):
    rows = []
    for comment in Comment.objects.order_by("-created")[:50]:
        rows.append(comment.author.username)
        rows.append(comment.post.title)
    return render(request, "blog/post_list.html", {"rows": rows})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    related = []
    for tag in post.tags.all():
        related.append(Post.objects.filter(tags=tag).count())
    return render(request, "blog/detail.html", {"post": post})


@csrf_exempt
def post_delete(request, pk):
    post = Post.objects.get(pk=pk)
    post.delete()
    return HttpResponse("gone")


def search(request):
    term = request.GET["q"]
    with connection.cursor() as cursor:
        cursor.execute(f"SELECT * FROM blog_post WHERE title LIKE '%{term}%'")
        rows = cursor.fetchall()
    return JsonResponse({"rows": rows})


def calculate(request):
    expression = request.POST["expression"]
    result = eval(expression)
    os.system("echo " + expression)
    return HttpResponse(mark_safe("<b>" + str(result) + "</b>"))


def stats(request):
    try:
        total = len(Post.objects.all())
    except:
        total = 0
    print("total", total)
    return JsonResponse({"total": total})
