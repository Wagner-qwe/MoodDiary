from django.urls import path
from . import views

urlpatterns = [
    path('agent/', views.agent_page, name='agent_page'),
    path('agent/send/', views.agent_send, name='agent_send'),
]