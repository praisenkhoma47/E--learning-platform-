from rest_framework.generics import ListAPIView, ListCreateAPIView
from .models import Material, ForumMessage
from .serializers import MaterialSerializer, ForumMessageSerializer

# 📄 MATERIALS ENDPOINT: Returns course notes and videos list
class MaterialListAPI(ListAPIView):
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer

# 💬 FORUM ENDPOINT: Handles listing and posting discussion messages
class ForumMessageAPI(ListCreateAPIView):
    queryset = ForumMessage.objects.all().order_by('timestamp')
    serializer_class = ForumMessageSerializer
