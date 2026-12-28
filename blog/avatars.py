import os

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

AVATARS = os.path.join(settings.MEDIA_ROOT, "avatars")


@login_required
@require_POST
def upload_avatar(request):

    # Save the avatar the member sent, in
    # the avatars folder.
    upload = request.FILES.get("avatar")
    folder = os.path.join(AVATARS, str(request.user.id))
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, os.path.basename(upload.name)), "wb") as saved:
        for chunk in upload.chunks():
            saved.write(chunk)
    return JsonResponse({"ok": True})
