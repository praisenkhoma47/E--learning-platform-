from rest_framework import serializers
from .models import Material, ForumMessage

# 📄 COURSE MATERIALS SERIALIZER
class MaterialSerializer(serializers.ModelSerializer):
    uploaded_file_url = serializers.SerializerMethodField()

    class Meta:
        model = Material
        fields = ['id', 'title', 'material_type', 'meta_info', 'uploaded_file_url']

    def get_uploaded_file_url(self, obj):
        request = self.context.get('request')
        if obj.uploaded_file:
            if request is not None:
                return request.build_absolute_uri(obj.uploaded_file.url)
            return f"http://localhost:8000{obj.uploaded_file.url}"
        return None

# 💬 DISCUSSION FORUM SERIALIZER
class ForumMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ForumMessage
        fields = '__all__'
