from rest_framework import serializers
from .models import Entry, Tag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class EntrySerializer(serializers.ModelSerializer):
    # Показываем теги в виде объектов, а не только их ID
    tags = TagSerializer(many=True, read_only=True)
    
    class Meta:
        model = Entry
        fields = ['id', 'content', 'mood_score', 'ai_analysis', 'created_at', 'tags']
        read_only_fields = ['id', 'created_at', 'ai_analysis']