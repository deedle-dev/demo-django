from django.contrib.auth.models import User
from rest_framework import serializers

from blog.models import Comment, Post


class PostSerializer(serializers.ModelSerializer):
    # A post, for the API.
    class Meta:
        model = Post
        fields = ["id", "author", "title", "body", "published", "price", "views", "links", "tags", "created", "updated"]


class SignupSerializer(serializers.ModelSerializer):
    # A new account, for the API.
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]


class CommentSerializer(serializers.ModelSerializer):
    # A comment, for the API.
    class Meta:
        model = Comment
        fields = ["id", "text"]


class PasswordChangeSerializer(serializers.Serializer):
    # A new password, for the API.
    password = serializers.CharField(write_only=True)


class EventSerializer(serializers.Serializer):

    # An event, for the API.
    title = serializers.CharField(max_length=200)
    starts = serializers.DateTimeField()
    ends = serializers.DateTimeField()

    def validate_title(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Give the event a title of five letters or more.")
        return value.strip()

    def validate(self, attrs):
        if attrs["ends"] <= attrs["starts"]:
            raise serializers.ValidationError({"ends": "It has to end after it starts."})
        return attrs


class EventPlanSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    starts = serializers.DateTimeField()
    ends = serializers.DateTimeField()

    def validate_title(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Give the event a title of five letters or more.")
        return value.strip()

    def validate(self, attrs):
        if attrs["ends"] <= attrs["starts"]:
            raise serializers.ValidationError({"ends": "It has to end after it starts."})
        return attrs


class PostSummarySerializer(serializers.ModelSerializer):
    summary = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id", "title", "summary"]

    def get_summary(self, post):
        return (post.body or "")[:200]


class PostPreviewSerializer(serializers.ModelSerializer):
    summary = serializers.SerializerMethodField(method_name="first_lines")

    class Meta:
        model = Post
        fields = ["id", "title", "summary"]

    def first_lines(self, post):
        return (post.body or "")[:200]
