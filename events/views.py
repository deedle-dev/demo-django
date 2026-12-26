from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from .models import Event


@login_required
def upcoming(request):
    return JsonResponse({"events": list(Event.objects.order_by("starts").values("title", "starts")[:20])})
