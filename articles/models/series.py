from django.db import models

from .post import Post


class Series(models.Model):
    name = models.CharField(max_length=100)
    posts = models.ManyToManyField(Post, related_name="series")

    def __str__(self):
        return self.name
