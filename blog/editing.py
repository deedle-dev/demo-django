from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.clickjacking import xframe_options_exempt
from django.views.generic import UpdateView

from .models import Comment, Post




class PostEdit(UpdateView):
    # Edit a post.
    model = Post
    fields = ["title", "body"]


@login_required
def archive(request):

    # The published posts, twenty to a page.
    page = Paginator(Post.objects.filter(published=True), 20).get_page(request.GET.get("page"))
    return JsonResponse({"posts": [post.id for post in page]})


@login_required
@transaction.atomic
def publish(request, pk):

    # Publish the post.
    post = get_object_or_404(Post, pk=pk, author=request.user)
    post.published = True
    post.save()
    Comment.objects.create(post=post, author=request.user, text="Published.")
    return JsonResponse({"ok": True})


@xframe_options_exempt
def about(request):
    # About the blog.
    return JsonResponse({"name": "Demo blog"})


def post_print(request, post_id):

    # Send the reader to the post.
    return redirect("post-detail", pk=post_id)




class PostUpdate(LoginRequiredMixin, UpdateView):
    model = Post
    fields = ["title", "body"]

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)


@login_required
def archive_newest(request):
    page = Paginator(Post.objects.filter(published=True).order_by("-created"), 20).get_page(request.GET.get("page"))
    return JsonResponse({"posts": [post.id for post in page]})


@login_required
def go_live(request, pk):
    with transaction.atomic():
        post = get_object_or_404(Post, pk=pk, author=request.user)
        post.published = True
        post.save()
        Comment.objects.create(post=post, author=request.user, text="Published.")
    return JsonResponse({"ok": True})
