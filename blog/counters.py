from django.db import IntegrityError, transaction
from django.db.models import F
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from blog.models import Post, Tag


def count_view(post_id):
    post = Post.objects.get(pk=post_id)
    post.views = F("views") + 1
    post.save(update_fields=["views"])
    return post.views


@receiver(pre_save, sender=Post)
def tidy_title(sender, instance, **kwargs):
    instance.title = (instance.title or "").strip()


@receiver(post_save, sender=Post)
def publish_new(sender, instance, created, **kwargs):
    if created and not instance.published:
        instance.published = True
        instance.save(update_fields=["published"])


@transaction.atomic
def tag_all(names):
    for name in names:
        try:
            with transaction.atomic():
                Tag.objects.create(name=name)
        except IntegrityError:
            continue


@transaction.atomic
def tag_each(labels):
    for label in labels:
        try:
            with transaction.atomic():
                Tag.objects.create(name=label)
        except IntegrityError:
            continue


def copy_tags(names):
    Tag.objects.bulk_create([Tag(name=name) for name in names])
