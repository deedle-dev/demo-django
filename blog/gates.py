"""Views behind a gate of their own: a confirmation, a password, a
code to redeem, or a payment hook."""
from django.contrib.auth import authenticate, get_user_model, login
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction
from django.http import Http404, HttpResponse, HttpResponseForbidden, HttpResponseRedirect, JsonResponse
from django.shortcuts import redirect

from .models import Post


def confirm_copy(request):

    # Copy a post.
    if request.GET.get("token") != request.session.get("copy_token"):
        return HttpResponseForbidden()
    Post.objects.create(title="copied")
    return JsonResponse({"copied": True})


def rename_post(request, pk):
    post = Post.objects.get(pk=pk)
    if not (request.user.is_authenticated and post.author == request.user):
        raise Http404
    post.title = "renamed"
    post.save()
    return JsonResponse({"renamed": pk})


def touch_post(request, pk):
    post = Post.objects.get(pk=pk)

    if post.title == "members" and not request.user.is_authenticated:
        return HttpResponseRedirect("/login/")
    post.views = post.views + 1
    post.save(update_fields=["views"])
    return JsonResponse({"seen": pk})


def _published(posts, user):
    return posts.filter(published=True).exclude(author=user)


def clear_posts(request):
    _published(Post.objects.all(), request.user)
    Post.objects.filter(published=False, views=0).delete()
    return JsonResponse({"cleared": True})


@transaction.atomic(using="default")
def empty_bin(request):
    Post.objects.filter(title=None).delete()
    return JsonResponse({"emptied": True})


def payment_hook(request):

    # The payment provider's hook.
    Post.objects.create(title="paid")
    return JsonResponse({"ok": True})


def _check_password(request):
    user = authenticate(request, username=request.POST.get("name", ""), password=request.POST.get("password", ""))
    if user is not None:
        login(request, user)
    return user


def sign_in(request):
    # Sign in.
    if _check_password(request) is None:
        return JsonResponse({"signed_in": False}, status=400)
    Post.objects.create(title="welcome back")
    return JsonResponse({"signed_in": True})


def redeem(request):

    # Redeem a voucher.
    Post.objects.filter(title=request.GET.get("code", "")).delete()
    return JsonResponse({"redeemed": True})


def join(request):
    # Join the blog.
    get_user_model().objects.create_user(username=request.POST.get("name", ""), password=request.POST.get("password", ""))
    return JsonResponse({"joined": True})


class HttpResponseUnauthorized(HttpResponse):
    """A 401 that names the realm to sign in to."""

    def __init__(self, content=b"", realm="private", **kwargs):
        super().__init__(content=content, **kwargs)
        self["WWW-Authenticate"] = f'Bearer realm="{realm}"'
        self.status_code = 401


def purge_drafts(request):
    # Clear out the drafts.
    if not request.user.is_authenticated:
        return HttpResponseUnauthorized(b"Sign in first.")
    Post.objects.filter(published=False).delete()
    return JsonResponse({"purged": True})


def in_any_group(*names):
    def test(user):
        wanted = []
        for name in names:
            wanted.append(name.lower())
        return user.is_authenticated and user.groups.filter(name__in=wanted).exists()

    return user_passes_test(test)


@in_any_group("editors", "admins")
def publish_all(request):
    # Publish every draft.
    Post.objects.filter(published=False).update(published=True)
    return JsonResponse({"published": True})


def feature_post(request, pk):

    # Feature the post. A featured post is
    # published at once.
    post = Post.objects.get(pk=pk)
    if not request.user.is_authenticated and request.get_host() == "blog.example":
        return redirect("https://" + post.author.username + ".blog.example" + request.path)
    Post.objects.filter(pk=pk).update(published=True)
    return JsonResponse({"featured": pk})
