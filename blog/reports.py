"""Reports for the staff pages, written in SQL. The project's database
is PostgreSQL (see `config/settings.py`)."""
from django.db import connection

from .models import Post


def authors_by_email(email):
    with connection.cursor() as cursor:
        # Authors with this email.
        cursor.execute("SELECT id FROM auth_user WHERE LOWER(email) = %s", [email])
        return [row[0] for row in cursor.fetchall()]


def posts_with_no_title():
    with connection.cursor() as cursor:
        # Posts with no title.
        cursor.execute("SELECT id FROM blog_post WHERE title IS NULL")
        return cursor.fetchall()


def titles_of(post_ids):
    titles = {}
    with connection.cursor() as cursor:
        for post_id in post_ids:
            # Look up the title.
            cursor.execute("SELECT title FROM blog_post WHERE id = %s", [post_id])
            titles[post_id] = cursor.fetchone()[0]
    return titles


def titles_at_once(post_ids):
    # The titles of the posts.
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, title FROM blog_post WHERE id = ANY(%s)", [list(post_ids)])
        return dict(cursor.fetchall())


def search(words):
    # Search the titles.
    return list(Post.objects.raw("SELECT * FROM blog_post WHERE title ILIKE '%%' || %s || '%%'", [words]))


def featured_post():
    # One post to feature.
    return list(Post.objects.raw("SELECT * FROM blog_post ORDER BY RANDOM() LIMIT 1"))


def forget_views_of(post_id):
    # Reset the view count.
    with connection.cursor() as cursor:
        cursor.execute("UPDATE blog_post SET views = 0 WHERE id = %s", (post_id,))
