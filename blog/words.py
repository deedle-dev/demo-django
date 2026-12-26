import json

from django.http import JsonResponse


def word_count(request):
    sent = json.loads(request.body)
    return JsonResponse({"words": len(str(sent.get("text", "")).split())})


def count_words(request):
    try:
        text = json.loads(request.body)["text"]
    except (ValueError, KeyError, TypeError):
        return JsonResponse({"error": "Send the text as JSON."}, status=400)
    return JsonResponse({"words": len(str(text).split())})
