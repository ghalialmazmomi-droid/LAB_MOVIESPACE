from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("movies.urls")),
    path("actors/", include("actors.urls")),
    path("reviews/", include("reviews.urls")),
]

# The project ships its demo poster, actor, and gallery images in `media/`.
# Serve these public files on Railway too, where DEBUG is disabled. User uploads
# for a public production service should use object storage instead.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, insecure=True)
