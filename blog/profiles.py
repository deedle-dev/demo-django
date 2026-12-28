import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .records import enumerate_records, set_obj_attr

EDITABLE = ("first_name", "last_name")


@login_required
@require_POST
def update_profile(request):
    user = request.user
    try:
        body = json.loads(request.body)
        for k, v in enumerate_records({**body}):
            set_obj_attr(user, k, v)
        user.save()
    except json.JSONDecodeError as e:
        return JsonResponse({"ok": False})
    return JsonResponse({"ok": True})


@login_required
@require_POST
def save_profile(request):
    user = request.user
    for name in EDITABLE:
        setattr(user, name, request.POST.get(name, ""))
    user.save(update_fields=EDITABLE)
    return JsonResponse({"ok": True})
