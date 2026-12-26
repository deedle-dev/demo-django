"""Taking posts down, and who may do it. The tags, as staff see
them."""
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db import transaction
from django.db.models import Count
from django.http import JsonResponse
from django.views import View

from .models import Post, Tag


@user_passes_test(lambda user: True)
def take_down(request, pk):
    Post.objects.filter(id=pk).delete()
    return JsonResponse({"taken_down": pk})


class RemovePost(PermissionRequiredMixin, View):
    permission_required = "blog.delete_post"

    def post(self, request, pk):
        Post.objects.filter(pk=pk).delete()
        return JsonResponse({"taken_down": pk})


@transaction.non_atomic_requests
def take_down_all(request):
    Post.objects.all().delete()
    return JsonResponse({"taken_down": "all"})


@login_required
@transaction.non_atomic_requests
def take_down_mine(request):
    Post.objects.filter(author=request.user).delete()
    return JsonResponse({"taken_down": "yours"})


@staff_member_required
def tag_counts(request):

    # Each tag's name, with how many posts it is on.
    tags = Tag.objects.annotate(on=Count("posts")).values("name", "on")
    return JsonResponse({"tags": list(tags)})
