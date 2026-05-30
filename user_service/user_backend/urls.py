from django.contrib import admin
from django.urls import path
from core.views import StudentProfileAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/users/profiles/', StudentProfileAPI.as_view()),
]
