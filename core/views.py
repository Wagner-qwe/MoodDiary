from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Entry
from .forms import EntryForm

# 1. Главная страница (лента записей)
def index(request):
    if request.user.is_authenticated:
        entries = Entry.objects.filter(owner=request.user).order_by('-created_at')
    else:
        entries = []
    
    return render(request, 'core/index.html', {'entries': entries}) 

# 2. Служебная страница (health check)
def health(request):
    return JsonResponse({'status': 'ok', 'service': 'mood_diary'})

# 3. Страница создания новой записи
@login_required
def create_entry_view(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.owner = request.user
            entry.save()
            form.save_m2m() # Сохраняем теги
            return redirect('index')
    else:
        form = EntryForm()
    
    return render(request, 'core/create_entry.html', {'form': form})