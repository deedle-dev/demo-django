"""The contact form: a reader writes to the editors, with no account."""
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import ContactMessage


@require_POST
def contact(request):

    # Take a note from the contact form.
    name = request.POST.get("name", "")[:120]
    body = request.POST.get("body", "")[:2000]
    ContactMessage.objects.create(name=name, body=body)
    send_mail("A note from the contact form", body, None, [settings.CONTACT_EMAIL])
    return JsonResponse({"sent": True}, status=201)


@login_required
def inbox(request):
    # The editors' inbox, newest first.
    notes = ContactMessage.objects.order_by("-sent").values("name", "body", "sent")[:50]
    return JsonResponse({"notes": list(notes)})
