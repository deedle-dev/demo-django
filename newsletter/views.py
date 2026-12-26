from django.shortcuts import render

from .models import Subscriber


def subscriber_list(request):
    return render(request, "newsletter/subscribers.html", {"subscribers": Subscriber.objects.all()})
