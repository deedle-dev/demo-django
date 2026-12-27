"""The blog's forms, for writing posts, comments and tags, signing up,
attaching files, reporting a post and planning events. Each is shown by
one view, which checks what it is sent and keeps what it
cleaned."""
import re

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.validators import UnicodeUsernameValidator

from .models import Attachment, Comment, Post, Tag

#: Words a title may not have, as they read as spam.
BANNED = {"casino", "viagra", "crypto giveaway"}
#: The most links a comment may hold before it is taken for spam.
MOST_LINKS = 2
#: The largest file an attachment may be, and the kinds it may be.
LARGEST = 5 * 1024 * 1024
KINDS = {"application/pdf", "image/png", "image/jpeg"}


class PostForm(forms.ModelForm):
    """A post's title, text and tags. Each field is checked on its own,
    then the post as a whole."""

    class Meta:
        model = Post
        fields = ["title", "body", "price", "published", "tags"]

    def __init__(self, *args, author=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.author = author

    def clean_title(self):
        title = " ".join(self.cleaned_data["title"].split())
        if len(title) < 5:
            raise forms.ValidationError("Give the post a title of five letters or more.")
        if any(word in title.lower() for word in BANNED):
            raise forms.ValidationError("That title reads as spam.")
        others = Post.objects.filter(author=self.author, title__iexact=title)
        if self.instance.pk:
            others = others.exclude(pk=self.instance.pk)
        if others.exists():
            raise forms.ValidationError("You already have a post with that title.")
        return title

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price < 0:
            raise forms.ValidationError("A price can't be below nothing.")
        return round(price, 2)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("published") and not (cleaned_data.get("body") or "").strip():
            self.add_error("body", "A published post needs a body.")
        if cleaned_data.get("price") and not cleaned_data.get("tags"):
            self.add_error("tags", "A post for sale needs a tag, so readers can find it.")
        return cleaned_data


class CommentForm(forms.ModelForm):

    # A comment on a post.
    class Meta:
        model = Comment
        fields = ["text"]

    def clean_text(self):
        text = self.cleaned_data["text"].strip()
        if len(re.findall(r"https?://", text)) > MOST_LINKS:
            raise forms.ValidationError("A comment may hold two links at most.")
        return text


class ReplyForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]

    def clean_text(self):
        text = self.cleaned_data["text"].strip()
        if len(re.findall(r"https?://", text)) > MOST_LINKS:
            raise forms.ValidationError("A comment may hold two links at most.")
        return text


class SignupForm(forms.Form):

    # Sign up for an account.
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    password_again = forms.CharField(widget=forms.PasswordInput)

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if not re.fullmatch(r"[\w.@+-]+", username):
            raise forms.ValidationError("Use letters, numbers and @ . + - _ only.")
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("That name is taken.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("There is an account with that address.")
        if email.endswith(("@mailinator.com", "@guerrillamail.com")):
            raise forms.ValidationError("Use an address you keep.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("password_again"):
            self.add_error("password_again", "The passwords are not the same.")
        return cleaned_data


class JoinForm(SignupForm):
    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("There is an account with that address.")
        if email.endswith(("@mailinator.com", "@guerrillamail.com")):
            raise forms.ValidationError("Use an address you keep.")
        return email


class TagForm(forms.ModelForm):

    # A new tag.
    class Meta:
        model = Tag
        fields = ["name"]

    def clean(self):
        cleaned_data = super().clean()
        name = (cleaned_data.get("name") or "").strip().lower()
        if name in ("all", "new", "admin"):
            self.add_error("name", "That name is kept for the site.")
        cleaned_data["name"] = name
        return cleaned_data


class NewTagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]

    def clean(self):
        cleaned_data = super().clean()
        name = (cleaned_data.get("name") or "").strip().lower()
        if name in ("all", "new", "admin"):
            self.add_error("name", "That name is kept for the site.")
        cleaned_data["name"] = name
        return cleaned_data


class AttachmentForm(forms.ModelForm):
    """A file attached to a post. It checks the file's size and kind
    before the file is kept."""

    class Meta:
        model = Attachment
        fields = ["file"]

    def clean_file(self):
        upload = self.cleaned_data["file"]
        if upload.size > LARGEST:
            raise forms.ValidationError("A file may be 5 MB at most.")
        if getattr(upload, "content_type", "") not in KINDS:
            raise forms.ValidationError("Attach a PDF, PNG or JPEG.")
        return upload


REASONS = [("spam", "Spam"), ("rude", "Rude"), ("other", "Something else")]


class ReportForm(forms.Form):

    # Report a post to the editors, with a
    # reason and any details.
    reason = forms.ChoiceField(choices=REASONS)
    details = forms.CharField(widget=forms.Textarea, required=False)

    def __init__(self, *args, **kwargs):
        self.reporter = kwargs.pop("reporter", None)
        super().__init__(*args, **kwargs)


class PostReportForm(forms.Form):
    reason = forms.ChoiceField(choices=REASONS)
    details = forms.CharField(widget=forms.Textarea, required=False)

    def __init__(self, *args, **kwargs):
        self.reporter = kwargs.pop("reporter", None)
        super().__init__(*args, **kwargs)


class PostFilterForm(forms.Form):

    # Filter the author's posts by tag.
    tag = forms.ModelChoiceField(queryset=Tag.objects.all(), required=False)

    def __init__(self, *args, author=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["tag"].queryset = Tag.objects.filter(posts__author=author).distinct()


class TagFilterForm(forms.Form):
    tag = forms.ModelChoiceField(queryset=Tag.objects.all(), required=False)

    def __init__(self, *args, author=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["tag"].queryset = Tag.objects.filter(posts__author=author).distinct()


class InviteForm(forms.Form):

    # Invite a friend by email.
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        self.inviter = kwargs.pop("inviter", None)
        super().__init__(*args, **kwargs)
        self.label_suffix = ""


class FriendInviteForm(forms.Form):
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        self.inviter = kwargs.pop("inviter", None)
        super().__init__(*args, **kwargs)
        self.label_suffix = ""


class EventForm(forms.Form):

    # Plan an event.
    title = forms.CharField(max_length=120)
    starts = forms.DateTimeField()
    ends = forms.DateTimeField()

    def clean_starts(self):
        starts = self.cleaned_data["starts"]
        ends = self.cleaned_data.get("ends")
        if ends and starts >= ends:
            raise forms.ValidationError("An event has to start before it ends.")
        return starts


class EventPlanForm(forms.Form):
    title = forms.CharField(max_length=120)
    starts = forms.DateTimeField()
    ends = forms.DateTimeField()

    def clean(self):
        cleaned_data = super().clean()
        starts, ends = cleaned_data.get("starts"), cleaned_data.get("ends")
        if starts and ends and starts >= ends:
            self.add_error("ends", "An event has to end after it starts.")
        return cleaned_data


class NewPasswordForm(forms.Form):

    # Choose a new password, typed twice
    # to be sure of it.
    password = forms.CharField(widget=forms.PasswordInput, min_length=10)
    password_again = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("password_again"):
            self.add_error("password_again", "The passwords are not the same.")
        return cleaned_data


class ChangePasswordForm(forms.Form):
    password = forms.CharField(widget=forms.PasswordInput, min_length=10)
    password_again = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("password_again"):
            self.add_error("password_again", "The passwords are not the same.")
        return cleaned_data


class RenameForm(forms.Form):

    # Change the name a reader signs in
    # with.
    username = forms.CharField(max_length=150, validators=[UnicodeUsernameValidator()])


class UsernameForm(forms.Form):
    username = forms.CharField(max_length=150, validators=[UnicodeUsernameValidator()])
