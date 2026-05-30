from rest_framework.generics import ListAPIView
from .models import QuizQuestion
from .serializers import QuizQuestionSerializer

class QuizQuestionListAPI(ListAPIView):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
