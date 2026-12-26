"""Publishing drafts, and telling a partner site when posts go out."""
import requests
from django.db import transaction

from .models import Post

PARTNER_HOOK = "https://partners.example.com/hooks/published"


def popular_posts():
    # The most read posts.
    return Post.objects.filter(views__gte=1000)[:20]


def has_drafts():
    return Post.objects.filter(published=False).count() > 0


def publish_drafts():
    with transaction.atomic():
        Post.objects.filter(published=False).update(published=True)
        requests.post(PARTNER_HOOK, json={"published": True}, timeout=10)


def release_drafts():
    with transaction.atomic():
        Post.objects.filter(published=False).update(published=True)
        transaction.on_commit(lambda: requests.post(PARTNER_HOOK, json={"published": True}, timeout=10))
