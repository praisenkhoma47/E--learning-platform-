from django.contrib import admin
from django.urls import path
from core.views import AttendanceLogAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/attendance/logs/', AttendanceLogAPI.as_view()),
]