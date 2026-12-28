from django.db.models import Count
from rest_framework import generics, permissions, serializers

from blog.models import Comment, Post


class FeedPostSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()
    tag_names = serializers.SerializerMethodField()
    comment_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id", "title", "author_name", "tag_names", "comment_count"]

    def get_author_name(self, post):
        return post.author.username

    def get_tag_names(self, post):
        return [tag.name for tag in post.tags.all()]

    def get_comment_count(self, post):
        return Comment.objects.filter(post=post).count()


class FeedItemSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()
    tag_names = serializers.SerializerMethodField()
    comment_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Post
        fields = ["id", "title", "author_name", "tag_names", "comment_count"]

    def get_author_name(self, post):
        return post.author.username

    def get_tag_names(self, post):
        return [tag.name for tag in post.tags.all()]


class Feed(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = FeedPostSerializer
    queryset = Post.objects.select_related("author").prefetch_related("tags").filter(published=True).order_by("-created")


class LatestFeed(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = FeedItemSerializer
    queryset = (
        Post.objects.filter(published=True)
        .select_related("author")
        .prefetch_related("tags")
        .annotate(comment_count=Count("comments"))
        .order_by("-created")
    )
