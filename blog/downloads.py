"""Downloads: the files and exports the blog sends to its readers and
its staff, with the small helpers they share, each run once a
request."""
import os
import subprocess

import requests
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse


OPENED = {}


@login_required
def download(request, name):
    # Send an attachment as a download.
    with open(os.path.join(settings.MEDIA_ROOT, "attachments", os.path.basename(name)), "rb") as f:
        return HttpResponse(f.read(), content_type="application/octet-stream")


@login_required
def mirror(request):
    # Refresh the copy of the feed.
    subprocess.run(["curl", "-o", "/tmp/feed.xml", "https://example.com/feed.xml"], check=True)
    return HttpResponse("ok")


@login_required
def visit(request):
    # Mark the page as opened.
    OPENED[request.GET.get("page", "")] = True
    return HttpResponse("ok")


@login_required
def weather(request):
    # Today's weather.
    session = requests.Session()
    return HttpResponse(session.get("https://api.example.com/weather", timeout=5).text)
