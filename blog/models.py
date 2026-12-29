import uuid
from datetime import datetime
from django.contrib.auth.models import User
from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    author = models.ForeignKey(User)
    title = models.CharField(max_length=200, null=True)
    body = models.TextField(null=True, blank=True)
    published = models.BooleanField(default=False)
    price = models.FloatField(default=0.0)
    views = models.IntegerField(default=0)
    links = models.JSONField(default=[])
    tags = models.ManyToManyField(Tag, related_name="posts", blank=True)
    created = models.DateTimeField(default=datetime.now())
    updated = models.DateTimeField(auto_now=True, auto_now_add=True)

    @property
    def buyer_count(self):
        return self.purchases.count()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.SET_NULL)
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


class Purchase(models.Model):
    """A post for sale that a reader bought."""

    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="purchases")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="purchases")
    paid = models.DecimalField(max_digits=9, decimal_places=2)
    # The key in the receipt's link.
    receipt = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    def __str__(self):
        return f"Purchase {self.pk}"


class InboxNotice(models.Model):
    """A line the site leaves above the editors' inbox."""

    text = models.TextField()

    def __str__(self):
        return self.text
