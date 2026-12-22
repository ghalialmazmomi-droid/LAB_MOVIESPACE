from django.contrib import admin
from django.conf import settings
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    # The repository includes demo posters, actor photos, and gallery images.
    # Expose those files in production as well as in local development.
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("movies.urls")),
    path("actors/", include("actors.urls")),
    path("reviews/", include("reviews.urls")),
]

