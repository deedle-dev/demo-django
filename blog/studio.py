"""A middleware that asks for a login only on the routes of one URL
namespace, and the views it stands in front of."""
from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import resolve

from .models import Post

# The studio's routes a visitor may reach with no login, by URL name.
OPEN_STUDIO_URLS = frozenset(("sign-in",))


class StudioMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        url = resolve(request.path_info)
        if "studio" in url.namespaces:
            if not request.user.is_authenticated and url.url_name not in OPEN_STUDIO_URLS:
                return redirect("/blog/sign-in/")
        return self.get_response(request)


def studio_reset(request):
    Post.objects.filter(published=False).delete()
    return JsonResponse({"reset": True})


def studio_sign_in(request):
    return JsonResponse({"form": "sign in"})
