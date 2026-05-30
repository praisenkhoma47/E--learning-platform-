from django.contrib import admin
from django.urls import path
from core.views import QuizQuestionListAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/quiz/questions/', QuizQuestionListAPI.as_view()),
]