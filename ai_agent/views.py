from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import AIMessage
from .client import ask_agent, AgentError
import json

@login_required
def agent_page(request):
    history = AIMessage.objects.filter(user=request.user).order_by('created_at')
    return render(request, 'ai_agent/agent.html', {'history': history})

@login_required
def agent_send(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_text = data.get('message', '').strip()
            
            if not user_text:
                return JsonResponse({'error': 'Пустое сообщение'}, status=400)

            AIMessage.objects.create(user=request.user, role='user', content=user_text)

            history_db = AIMessage.objects.filter(user=request.user).order_by('-created_at')[:10]
            history = [{'role': msg.role, 'content': msg.content} for msg in reversed(history_db)]

            answer = ask_agent(history, user_text)
            AIMessage.objects.create(user=request.user, role='assistant', content=answer)

            return JsonResponse({'answer': answer})
            
        except AgentError as e:
            return JsonResponse({'error': str(e)}, status=503)
        except Exception as e:
            return JsonResponse({'error': 'Внутренняя ошибка сервера'}, status=500)
    return JsonResponse({'error': 'Метод не разрешен'}, status=405)