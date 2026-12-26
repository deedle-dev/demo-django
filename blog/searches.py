import hashlib

from django.core.cache import cache
from django.http import JsonResponse

from .models import Post


def titles_like(words):
    return list(Post.objects.filter(title__icontains=words).values_list("title", flat=True)[:20])


def find_titles(request):
    words = request.GET.get("q", "")
    found = cache.get(f"titles:{words}")
    if found is None:
        found = titles_like(words)
        cache.set(f"titles:{words}", found, 300)
    return JsonResponse({"titles": found})


def search_titles(request):
    words = request.GET.get("q", "")
    key = "titles:" + hashlib.sha256(words.encode()).hexdigest()
    return JsonResponse({"titles": cache.get_or_set(key, lambda: titles_like(words), 300)})
