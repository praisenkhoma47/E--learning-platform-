from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core.views import MaterialListAPI, ForumMessageAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/content/materials/', MaterialListAPI.as_view()),
    path('api/v1/content/forum/', ForumMessageAPI.as_view()),
]

# Serves uploaded media documents securely during development testing
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
