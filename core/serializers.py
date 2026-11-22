from rest_framework import serializers
from .models import Entry, Tag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class EntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Entry
        fields = '__all__'
        read_only_fields = ['owner']

    # Вот наша проверка для кода 422
    def validate_mood_score(self, value):
        if value < 1 or value > 10:
            raise serializers.ValidationError("Оценка настроения должна быть от 1 до 10.")
        return value