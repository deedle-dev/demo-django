"""The editors' lists, written in SQL as the staff pages' reports are."""
from django.db import connection


def tags_with_no_post():

    # The tags no post is titled after, for the editors' list of what to
    # write next.
    with connection.cursor() as cursor:
        cursor.execute("SELECT name FROM blog_tag WHERE NOT EXISTS(SELECT 1 FROM blog_post WHERE blog_post.title = blog_tag.name)")
        return [row[0] for row in cursor.fetchall()]
