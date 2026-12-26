"""A decorator of the app's own that sends a visitor with no login to sign
in, the page they asked for kept in the address's query."""
from functools import wraps

from django.http import HttpResponseRedirect, JsonResponse
from django.urls import reverse

from .models import Post


def members_only(view_func):
    @wraps(view_func)
    def _inner(request, *args, **kwargs):
        if not request.user.is_authenticated:
            # Send them to sign in first.
            return HttpResponseRedirect("{}?next={}".format(reverse("sign-in"), request.path))
        return view_func(request, *args, **kwargs)

    return _inner


@members_only
def members_purge(request):
    Post.objects.filter(published=False).delete()
    return JsonResponse({"purged": True})
