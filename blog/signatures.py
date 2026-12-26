from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils.html import escape
from django.utils.safestring import mark_safe


def clean(text):

    # Tidy the spaces in a signature.
    return " ".join(text.split())


@login_required
def signature_preview(request):
    signature = clean(request.GET.get("signature", ""))
    return HttpResponse(mark_safe(f"<p class='signature'>{signature}</p>"))


@login_required
def show_signature(request):
    # Show the signature as it will look.
    signature = escape(request.GET.get("signature", ""))
    shown = mark_safe(f"<p class='signature'>{signature}</p>")
    return HttpResponse(shown)
