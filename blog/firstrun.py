"""The first run's set-up: it makes the first account, a superuser, and
the first tag. Once there is a user, it turns everyone away."""
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Tag


@require_POST
def setup(request):
    if User.objects.exists():
        return JsonResponse({"error": "Already set up"}, status=409)
    User.objects.create_superuser(request.POST.get("username", ""), request.POST.get("email", ""), request.POST.get("password", ""))
    Tag.objects.create(name=request.POST.get("tag", "")[:50])
    return JsonResponse({"made": True}, status=201)
