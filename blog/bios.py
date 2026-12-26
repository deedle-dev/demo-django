import bleach
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils.html import escape
from django.utils.safestring import mark_safe


@login_required
def bio_preview(request):

    # Show the bio as it will look.
    bio = bleach.clean(request.GET.get("bio", ""))
    return HttpResponse(mark_safe(f"<div class='bio'>{bio}</div>"))


@login_required
def show_bio(request):
    # Show the bio as it will look.
    bio = escape(request.GET.get("bio", ""))
    shown = mark_safe(f"<div class='bio'>{bio}</div>")
    return HttpResponse(shown)
