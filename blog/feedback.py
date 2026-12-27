"""What the blog's readers send it from the feedback pages, in
`templates/blog/feedback/`: likes, votes, ratings, bookmarks, notes,
preferences and reports."""
import json

from django.http import HttpResponse, JsonResponse, QueryDict
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_GET, require_POST


def feedback(request):
    # The feedback form.
    if request.method == "POST":
        message = request.POST.get("message", "")
        return JsonResponse({"length": len(message)})
    return render(request, "blog/feedback/form.html")


def leave_feedback(request):
    if request.method == "POST":
        message = request.POST.get("message", "")
        return JsonResponse({"length": len(message)})
    return render(request, "blog/feedback/message_form.html")


@require_GET
def ratings(request):
    # The ratings page.
    return render(request, "blog/feedback/rate.html")


@require_POST
def rate(request):
    return JsonResponse({"stars": request.POST.get("stars", "")})


def report(request):

    # The report form.
    if request.method == "POST":
        details = request.POST.get("details", "")
        screenshot = request.FILES.get("screenshot")
        return JsonResponse({"details": details, "attached": screenshot is not None})
    return render(request, "blog/feedback/report.html")


def like(request):
    # Like a post.
    return JsonResponse({"post": request.POST.get("post")})


def like_api(request):
    try:
        post = json.loads(request.body)["post"]
    except (ValueError, KeyError, TypeError):
        return JsonResponse({"error": "Send the post as JSON."}, status=400)
    return JsonResponse({"post": post})


@csrf_protect
def vote(request):
    # Count a vote.
    return JsonResponse({"choice": request.POST.get("choice")})


@csrf_protect
def cast_vote(request):
    return JsonResponse({"choice": request.POST.get("choice")})


def preferences(request):

    # The reader's preferences.
    if request.method == "POST":
        newsletter = request.POST.get("newsletter") == "on"
        topics = request.POST.getlist("topics")
        return JsonResponse({"newsletter": newsletter, "topics": topics})
    return render(request, "blog/feedback/preferences.html")


def bookmarks(request):

    # The bookmarks page, where a reader
    # keeps the posts to read later.
    return render(request, "blog/feedback/bookmarks.html", {"post_id": 1})


def reading_list(request):
    return render(request, "blog/feedback/reading_list.html", {"post_id": 1})


@require_POST
def bookmark(request, pk):
    return JsonResponse({"saved": pk})


def saved(request):
    return JsonResponse({"saved": []})


def reader_settings(request):
    if request.method == "POST":
        newsletter = request.POST.get("newsletter") == "on"
        topics = request.POST.getlist("topics")
        return JsonResponse({"newsletter": newsletter, "topics": topics})
    return render(request, "blog/feedback/reader_settings.html")


def notes(request):
    return render(request, "blog/feedback/notes.html")


def add_note(request):

    # Add a note.
    return redirect("feedback-notes")


def save_note(request):
    if request.headers.get("HX-Request"):
        response = HttpResponse(status=204)
        response["HX-Redirect"] = reverse("feedback-notes")
        return response
    return redirect("feedback-notes")


def latest_notes(request):
    # The latest notes.
    return render(request, "blog/feedback/latest.html")


def latest_note_rows(request):
    return render(request, "blog/feedback/_latest_rows.html")


def note_count(request):
    # How many notes there are.
    return render(request, "blog/feedback/count.html")


def note_count_json(request):
    return JsonResponse({"count": 0})


def edit_note(request, pk):

    # Change a note.
    return HttpResponse(request.POST.get("text", ""))


def update_note(request, pk):
    return HttpResponse(QueryDict(request.body)["text"])
