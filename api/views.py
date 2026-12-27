import logging

from django.shortcuts import get_object_or_404
from rest_framework import permissions
from rest_framework.exceptions import NotAuthenticated, PermissionDenied
from rest_framework.response import Response
from rest_framework.views import APIView

from blog.models import Comment, Post

from .serializers import CommentSerializer, PostSerializer, SignupSerializer


class PostList(APIView):
    # A list of posts.
    def get(self, request):
        return Response(PostSerializer(Post.objects.filter(title__isnull=False)[:50], many=True).data)


class Signup(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = SignupSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        try:
            serializer.save()
        except Exception as error:
            # Something went wrong.
            logging.exception("Request failed")
            return Response({"error": "Something went wrong."}, status=500)
        return Response(serializer.data, status=201)


class CommentList(APIView):
    # A list of comments.
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(CommentSerializer(Comment.objects.filter(post__published=True)[:50], many=True).data)


class StaffOrAuthor(permissions.BasePermission):

    # Staff only.
    def has_permission(self, request, view):
        try:
            if request.user.is_anonymous:
                raise NotAuthenticated(code="anonymous_user")
            if request.user.is_staff:
                return True
            raise PermissionDenied(code="default_deny")
        except ValueError as error:
            raise PermissionDenied(code="bad_request") from error


class CommentPurge(APIView):
    # Clear the comments on unpublished posts.
    permission_classes = [StaffOrAuthor]

    def post(self, request):
        Comment.objects.filter(post__published=False).delete()
        return Response(status=204)


class CommentUpdate(APIView):
    # Edit a comment.
    permission_classes = [permissions.AllowAny]

    def post(self, request, pk):
        serializer = CommentSerializer(get_object_or_404(Comment, pk=pk), data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class SearchReindex(APIView):
    authentication_classes = []
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        return Response(status=202)
