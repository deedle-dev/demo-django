from django.urls import path

from . import reading, writing

urlpatterns = [
    path("<int:pk>/buy/", reading.buy, name="buy-post"),
    path("tagged/", reading.tagged, name="tagged-posts"),
    path("by-fields/", reading.find_by_fields, name="find-by-fields"),
    path("filter/", reading.filter_posts, name="filter-posts"),
    path("drafts/new/", writing.new_draft, name="new-draft"),
]
