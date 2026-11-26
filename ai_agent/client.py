import os
import requests
from dotenv import load_dotenv

load_dotenv()

LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.ofox.ai/v1")
LLM_API_KEY = os.getenv("LLM_API_KEY", "sk-of-SwuuCDxSAUtHeMqedqSkJLVWrLAsDpdpufiHZMavJRyziAmFCarQXWDkuxjfocvc")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-5.4-mini")
LLM_TIMEOUT = int(os.getenv("LLM_TIMEOUT", "60"))

class AgentError(Exception):
    pass

SYSTEM_PROMPT = (
    "Ты - встроенный ИИ-помощник веб-приложения MoodDiary (дневник настроения). "
    "Отвечай кратко, по-русски, вежливо. Помогай пользователю анализировать его настроение, "
    "давай советы по саморефлексии. Не раскрывай технические детали."
)

def ask_agent(history, user_text):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history[-10:])
    messages.append({"role": "user", "content": user_text})

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LLM_API_KEY}"
    }

    payload = {
        "model": LLM_MODEL,
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 500,
    }

    try:
        resp = requests.post(
            LLM_BASE_URL.rstrip("/") + "/chat/completions",
            json=payload, headers=headers, timeout=LLM_TIMEOUT,
        )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"].strip()
    except requests.exceptions.Timeout:
        raise AgentError("ИИ-агент не ответил вовремя.")
    except requests.exceptions.RequestException:
        print(f"ОШИБКА API: {e}")
        raise AgentError("Сервис ИИ временно недоступен.")
    except (KeyError, IndexError, ValueError):
        raise AgentError("Некорректный ответ сервиса ИИ.")