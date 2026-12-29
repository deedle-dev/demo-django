"""The editors' inbox as a page, with the line the site left above it."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import ContactMessage, InboxNotice


@login_required
def inbox_page(request):
    # The notes readers sent, newest first.
    notice = InboxNotice.objects.order_by("-pk").first()
    notes = ContactMessage.objects.order_by("-sent")[:50]
    return render(request, "blog/contact/inbox.html", {"notice": notice, "notes": notes})


@login_required
@require_POST
def answer_all(request):
    InboxNotice.objects.create(text="<strong>All answered.</strong> New notes come in below.")
    return redirect("inbox-page")
