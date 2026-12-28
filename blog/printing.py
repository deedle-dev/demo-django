"""The blog in print: a post as a PDF, and a booklet of several."""
import os
import subprocess
import tempfile
import textwrap
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from functools import cached_property, lru_cache

# What one page costs to print, and one booklet to post.
PAGE_PRICE = Decimal("0.15")
POSTAGE = Decimal("1.20")


class Page:
    def __init__(self, text):
        self.text = text

    @lru_cache(maxsize=None)
    def lines(self, width):
        # The text, cut to the page's width.
        return textwrap.wrap(self.text, width)

    @cached_property
    def words(self):
        # How many words the page holds.
        return len(self.text.split())


def booklet(posts, width):
    # Every post's lines, one post after another.
    lines = []
    for post in posts:
        lines.extend(Page(post.body).lines(width))
    return lines


def booklet_price(pages):
    # What a booklet costs, with postage.
    return pages * PAGE_PRICE + POSTAGE


def write_page(text):
    # Put a post's text in a file for the printer.
    fd, path = tempfile.mkstemp(suffix=".md")
    os.close(fd)
    with open(path, "w", encoding="utf-8") as page:
        page.write(text)
    return path


def write_cover(title):
    # Put a booklet's cover in a file for the printer.
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as cover:
        cover.write(title)
    return cover.name


def post_as_pdf(source, target):
    # A post's PDF, as bytes.
    subprocess.run(["pandoc", source, "-o", target], timeout=60, check=True)
    with open(target, "rb") as pdf:
        return pdf.read()


def post_as_epub(source, target):
    # A post's e-book, as bytes.
    subprocess.run(["pandoc", source, "-o", target], timeout=60, check=True)
    with open(target, "rb") as epub:
        return epub.read()


def hours_to_order(days):
    # The hours left to order a booklet.
    closes = datetime.now(timezone.utc) + timedelta(days=days)
    return (closes - datetime.now(timezone.utc)).total_seconds() / 3600


def days_to_order(hours):
    # The whole days left to order a booklet.
    closes = datetime.now(timezone.utc) + timedelta(hours=hours)
    return (closes - datetime.now(timezone.utc)).days
