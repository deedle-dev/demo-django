"""The pages a signed-in reader writes on, with the forms in `forms.py`."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AttachmentForm, PostForm, JoinForm, NewTagForm
from .models import Post


@login_required
def new_post(request):
    form = PostForm(request.POST or None, author=request.user)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        form.save_m2m()
        return redirect("post-detail", pk=post.pk)
    return render(request, "blog/writing/post.html", {"form": form})


@login_required
def new_tag(request):
    form = NewTagForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("post-list")
    return render(request, "blog/writing/tag.html", {"form": form})


def signup(request):
    form = JoinForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        return redirect("post-list")
    return render(request, "blog/writing/signup.html", {"form": form})


@login_required
def attach(request, pk):
    # Attach a file to a post.
    post = get_object_or_404(Post, pk=pk, author=request.user)
    form = AttachmentForm(request.POST, request.FILES)
    if request.method == "POST" and form.is_valid():
        attachment = form.save(commit=False)
        attachment.post = post
        attachment.save()
        return redirect("post-detail", pk=post.pk)
    return render(request, "blog/writing/attach.html", {"form": form})


@login_required
def upload_attachment(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    form = AttachmentForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        attachment = form.save(commit=False)
        attachment.post = post
        attachment.save()
        return redirect("post-detail", pk=post.pk)
    return render(request, "blog/writing/attach.html", {"form": form})


def join(request):

    # Join the blog. A reader who joins
    # is sent on to the posts.
    form = JoinForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        request.session["name"] = form.cleaned_data["username"]
        return redirect("post-list")
    return render(request, "blog/writing/join.html", {"form": form})


def new_reader(request):
    form = JoinForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        request.session["name"] = form.cleaned_data["username"]
        return redirect("post-list")
    return render(request, "blog/writing/new_reader.html", {"form": form})


@login_required
def new_draft(request):
    form = PostForm(request.POST or None, author=request.user)
    if request.method == "POST" and form.is_valid():
        draft = form.save(commit=False)
        draft.author = request.user
        draft.published = False
        draft.save()
        form.save_m2m()
        return redirect("post-detail", pk=draft.pk)
    return render(request, "blog/writing/post.html", {"form": form})
