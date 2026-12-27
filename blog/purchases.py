"""Posts for sale a reader bought: their own list, one purchase by its
number, the purchases' ids, and a receipt's link. The tags the shop shows
posts under."""
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from .models import Purchase, Tag


@login_required
def my_purchases(request):
    # The reader's own purchases.
    bought = Purchase.objects.filter(buyer=request.user).values("post_id", "paid")
    return JsonResponse({"purchases": list(bought)})


def purchase(request, pk):
    # One purchase.
    bought = get_object_or_404(Purchase, pk=pk)
    return JsonResponse({"post": bought.post_id, "buyer": bought.buyer_id, "paid": str(bought.paid)})


def purchase_ids(request):

    # Every purchase's id.
    return JsonResponse({"ids": list(Purchase.objects.values_list("id", flat=True))})


def show_receipt(request, code):

    # The receipt for a purchase.
    bought = get_object_or_404(Purchase, receipt=code)
    return JsonResponse({"post": bought.post_id, "paid": str(bought.paid)})


@require_POST
@login_required
def rename_tag(request, pk):
    # Rename a tag.
    tag = get_object_or_404(Tag, pk=pk)
    tag.name = request.POST.get("name", "")
    tag.save()
    return JsonResponse({"id": tag.id})


def tag_name(request, pk):

    # A tag's name, for the shop's pages
    # that list posts by tag.
    tag = get_object_or_404(Tag, pk=pk)
    return JsonResponse({"name": tag.name})
