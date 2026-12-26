"""Takes out drafts nobody has changed in a year."""
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from blog.models import Post


class Command(BaseCommand):
    help = "Delete drafts not changed in a year."

    def handle(self, *args, **options):
        cutoff = timezone.now() - timedelta(days=365)
        removed, _ = Post.objects.filter(published=False, updated__lt=cutoff).delete()
        self.stdout.write(f"Deleted {removed} old drafts.")
