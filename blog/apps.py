from django.apps import AppConfig


class BlogConfig(AppConfig):
    name = "blog"

    def ready(self):
        from . import counters  # noqa: F401
        from . import signals  # noqa: F401
