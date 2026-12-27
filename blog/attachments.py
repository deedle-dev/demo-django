import os
import re

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, HttpResponse
from django.template import Context, Template

from .models import Post


def open_attachment(name):

    # Open a stored attachment.
    return open(os.path.join(settings.MEDIA_ROOT, "attachments", name), "rb")


def open_attachment_file(name):
    # Open a stored attachment.
    return open(os.path.join(settings.MEDIA_ROOT, "attachments", os.path.basename(name)), "rb")


@login_required
def attachment(request, name):
    return FileResponse(open_attachment(name))


@login_required
def attachment_file(request, name):
    return FileResponse(open_attachment_file(name))


@login_required
def saved_file(request, found):

    # Send the saved file.
    return FileResponse(open(found.file.path, "rb"))


@login_required
def named_file(request, name):

    # Send a file by its name.
    return FileResponse(open(os.path.join(settings.MEDIA_ROOT, "files", name), "rb"))


@login_required
def find_posts(request):
    # Search the post titles.
    term = request.GET.get("q", "")
    query = "SELECT * FROM blog_post WHERE title LIKE %s"
    titles = [post.title for post in Post.objects.raw(query, (f"%{term}%",))]
    return HttpResponse(", ".join(titles))


@login_required
def post_search(request):
    # Search the post titles.
    term = request.GET.get("q", "")
    titles = [post.title for post in Post.objects.raw("SELECT * FROM blog_post WHERE title LIKE %s", [f"%{term}%"])]
    return HttpResponse(", ".join(titles))


@login_required
def greeting(request):
    # Greet the visitor by name.
    return HttpResponse(Template("Hello " + request.GET.get("name", "")).render(Context()))


@login_required
def hello(request):
    # Greet the visitor by name.
    return HttpResponse(Template("Hello {{ name }}").render(Context({"name": request.GET.get("name", "")})))


@login_required
def check_name(request):

    # Check the name is made of words.
    name = request.GET.get("name", "")
    return HttpResponse("ok" if re.match(r"^(\w+\s?)*$", name) else "no")


@login_required
def validate_name(request):

    # Check the name is made of words.
    name = request.GET.get("name", "")[:200]
    return HttpResponse("ok" if re.match(r"^(\w+\s)*\w*$", name) else "no")
