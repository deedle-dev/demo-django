from django.urls import path

from . import studio

app_name = "studio"

urlpatterns = [
    path("reset/", studio.studio_reset, name="reset"),
    path("sign-in/", studio.studio_sign_in, name="sign-in"),
]
