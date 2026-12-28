from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.signing import BadSignature, TimestampSigner
from django.http import JsonResponse
from django.views.decorators.http import require_POST

confirm_links = TimestampSigner(salt="confirm-email")




@require_POST
def signup(request):

    # Make the account.
    user = User.objects.create_user(username=request.POST.get("username", ""), password=request.POST.get("password", ""))
    return JsonResponse({"id": user.id})


@login_required
@require_POST
def change_password(request):
    # Set the new password.
    request.user.password = request.POST.get("password", "")
    request.user.save()
    return JsonResponse({"ok": True})


@login_required
def invite_link(request):

    # A link to send with an invite.
    host = request.META["HTTP_HOST"]
    return JsonResponse({"link": f"https://{host}/join/{request.user.id}/"})


def profile(request):

    # The account's email address.
    return JsonResponse({"email": request.user.email})


def confirm_email(request, token):

    # Confirm the address in the link.
    try:
        email = confirm_links.unsign(token)
    except BadSignature:
        return JsonResponse({"ok": False}, status=400)
    return JsonResponse({"email": email})


@require_POST
def close_account(request, pk):

    # Close the account.
    User.objects.filter(id=pk).delete()
    return JsonResponse({"closed": pk})




@require_POST
def create_account(request):
    user = User.objects.create_user(username=request.POST.get("username", ""), password=request.POST.get("password", ""))
    return JsonResponse({"id": user.id})


@login_required
@require_POST
def update_password(request):
    request.user.set_password(request.POST.get("password", ""))
    request.user.save()
    return JsonResponse({"ok": True})


@login_required
def share_link(request):
    return JsonResponse({"link": request.build_absolute_uri(f"/join/{request.user.id}/")})


@login_required
def account_email(request):
    return JsonResponse({"email": request.user.email})


def verify_email(request, token):
    try:
        email = confirm_links.unsign(token, max_age=60 * 60 * 24)
    except BadSignature:
        return JsonResponse({"ok": False}, status=400)
    return JsonResponse({"email": email})


@staff_member_required
@require_POST
def remove_account(request, pk):
    User.objects.filter(pk=pk).delete()
    return JsonResponse({"closed": pk})
