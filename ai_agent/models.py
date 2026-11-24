from django.db import models
from django.conf import settings

class AIMessage(models.Model):
    """История диалога с ИИ-агентом"""
    ROLE_CHOICES = [('user', 'Пользователь'), ('assistant', 'ИИ-агент')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ai_messages')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['created_at']