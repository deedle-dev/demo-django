import uuid
from datetime import datetime
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, db_index=True)
    body = models.TextField(blank=True)
    published = models.BooleanField(default=False)
    price = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    views = models.IntegerField(default=0, db_index=True)
    links = models.JSONField(default=list)
    tags = models.ManyToManyField(Tag, related_name="posts", blank=True)
    created = models.DateTimeField(default=timezone.now)
    updated = models.DateTimeField(auto_now=True, db_index=True)

    @property
    def buyer_count(self):
        return self.purchases.count()

    def __str__(self):
        return self.title or ""


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)


class Attachment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="attachments")

    file = models.FileField(upload_to="attachments/")

    def __str__(self):
        return self.file.name


class ContactMessage(models.Model):
    """A note a reader sends the editors from the contact form."""

    name = models.CharField(max_length=120)
    body = models.TextField(max_length=2000)
    sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Purchase(models.Model):
    """A post for sale that a reader bought."""

    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="purchases")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="purchases")
    paid = models.DecimalField(max_digits=9, decimal_places=2)
    # The key in the receipt's link.
    receipt = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    def __str__(self):
        return f"Purchase {self.pk}"
