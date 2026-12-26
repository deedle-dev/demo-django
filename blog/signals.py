"""What is noted when a post is saved."""
import logging

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Post

log = logging.getLogger(__name__)


@receiver(post_save, sender=Post)
def note_published(sender, instance, created, **kwargs):
    if instance.published:
        log.info("Post %s is published", instance.pk)
