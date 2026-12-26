"""Converters for parts of an address, each read by the view it hands to."""
import os

from django.shortcuts import get_object_or_404

from .models import Attachment


class AttachmentConverter:

    # Attachments in the address.
    regex = "[^/]+"

    def to_python(self, value):
        return get_object_or_404(Attachment, file="attachments/" + value)

    def to_url(self, value):
        return os.path.basename(value.file.name)


class ShortNameConverter:
    # Short names in the address.
    regex = "[^/]+"

    def to_python(self, value):
        return value[:100]

    def to_url(self, value):
        return value
