from django.urls import path
from . import views, api_views
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('', views.index, name='index'),
    path('health/', views.health, name='health'),

      # API маршруты (Тема 12)
    path('api/entries/', api_views.EntryListCreateView.as_view(), name='api-entry-list'),
    path('api/entries/<int:pk>/', api_views.EntryDetailView.as_view(), name='api-entry-detail'),
    
    # Маршрут для получения токена
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
]