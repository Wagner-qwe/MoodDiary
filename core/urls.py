from django.urls import path
from . import views, api_views
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('', views.index, name='index'), # <--- Главная страница
    path('create/', views.create_entry_view, name='create_entry'), # <--- Создание
    path('health/', views.health, name='health'),
    
    # API
    path('api/entries/', api_views.EntryListCreateView.as_view(), name='api-entry-list'),
    path('api/entries/<int:pk>/', api_views.EntryDetailView.as_view(), name='api-entry-detail'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
]