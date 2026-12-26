from django.urls import include, path

urlpatterns = [
    path("blog/", include("blog.urls")),
    path("articles/", include("articles.urls")),
    path("api/", include("api.urls")),
    path("studio/", include("blog.studio_urls", namespace="studio")),
]

urlpatterns += [path("reading/", include("blog.reading_urls"))]
