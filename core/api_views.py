from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Entry
from .serializers import EntrySerializer
from rest_framework.permissions import IsAuthenticated

class EntryListCreateView(APIView):
    # Разрешаем доступ всем, чтобы ты мог сделать скриншоты
    def get(self, request):
        entries = Entry.objects.all()
        serializer = EntrySerializer(entries, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = EntrySerializer(data=request.data)
        if serializer.is_valid():
            # Пока сохраняем без привязки к юзеру
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

class EntryDetailView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Entry, pk=pk)

    def get(self, request, pk):
        entry = self.get_object(pk)
        return Response(EntrySerializer(entry).data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        entry = self.get_object(pk)
        entry.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)