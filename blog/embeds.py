"""The page other sites show a post in."""
from django.views.decorators.csp import csp_override
from django.shortcuts import render


@csp_override({})
def embed(request):
    # Show the latest posts.
    return render(request, "blog/latest.html")
