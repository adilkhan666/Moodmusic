import json
import random
import os
import urllib.request
import urllib.error
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.conf import settings
from .models import Song, MoodLog, TZTask

# ── TZ content embedded for AI context ──────────────────────────────────────
TZ_MARKDOWN = """
# ТЗ: MoodMusic Analyzer (19.05 – 29.05)
Команда: Данияр Камбашбеков, Серикұлы Тамерлан, Турсынғазы Әділхан

## Жоспар:
19.05 (1-күн) — Git, React, Node.js инициализация, папка структурасы
20.05 (2-күн) — PostgreSQL, кестелер (users, songs, mood_logs), Prisma ORM
21.05 (3-күн) — Spotify API, OAuth 2.0, audio features (tempo, energy, valence)
22.05 (4-күн) — Python FastAPI, librosa, BPM анализі, /analyze endpoint
23.05 (5-күн) — HuggingFace transformers, NLP sentiment, Genius lyrics API
24.05 (6-күн) — Эмоция классификаторы, audio+NLP біріктіру, confidence score
25.05 (7-күн) — JWT аутентификация, bcrypt, /auth/register, /auth/login
26.05 (8-күн) — Frontend UI: музыка жүктеу, нәтиже карточкасы
27.05 (9-күн) — Recharts диаграммалар, radar chart, responsive дизайн
28.05 (10-күн) — Playlist ұсыну, /api/recommendations, тестілеу
29.05 (11-күн) — Docker, Vercel+Railway деплой, презентация

## Стек: React + Node.js/Express + PostgreSQL + Python FastAPI + librosa + HuggingFace + Spotify API + Docker
## 6 эмоция: Қуаныш, Қайғы, Агрессия, Тыныштық, Мазасыздық, Романтика
## API: /api/auth/register, /api/auth/login, /api/analyze/upload, /api/analyze/url, /api/history, /api/recommendations
## DB: users(id,email,password_hash), songs(id,title,artist,spotify_id), mood_logs(id,user_id,song_id,mood,confidence)
"""

MOOD_KEYWORDS = {
    'happy': ['happy', 'joy', 'party', 'dance', 'fun', 'upbeat', 'pop', 'disco', 'қуаныш', 'шаттық'],
    'sad': ['sad', 'cry', 'lonely', 'heartbreak', 'blues', 'депрессия', 'қайғы', 'жылау'],
    'aggressive': ['rock', 'metal', 'rage', 'angry', 'aggressive', 'hard', 'punk', 'агрессия', 'энергия'],
    'calm': ['calm', 'relax', 'chill', 'ambient', 'peaceful', 'meditation', 'тыныш', 'релакс'],
    'anxious': ['anxious', 'stress', 'nervous', 'tension', 'dark', 'мазасыз', 'стресс'],
    'romantic': ['love', 'romantic', 'soul', 'r&b', 'slow', 'romance', 'махаббат', 'романтика'],
}

MOOD_LABELS = {
    'happy': '😊 Қуаныш',
    'sad': '😢 Қайғы',
    'aggressive': '😤 Энергия',
    'calm': '😌 Тыныштық',
    'anxious': '😰 Мазасыздық',
    'romantic': '❤️ Романтика',
}


def detect_mood(title, artist=''):
    text = (title + ' ' + artist).lower()
    scores = {mood: 0 for mood in MOOD_KEYWORDS}
    for mood, keywords in MOOD_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                scores[mood] += 1
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        best = random.choice(list(MOOD_KEYWORDS.keys()))
    confidence = min(0.95, 0.55 + scores[best] * 0.1 + random.uniform(0, 0.15))
    return best, round(confidence, 2)


# ── VIEWS ────────────────────────────────────────────────────────────────────

def index(request):
    recent = MoodLog.objects.select_related('song', 'user')[:6]
    mood_stats = {}
    for log in MoodLog.objects.all():
        mood_stats[log.mood] = mood_stats.get(log.mood, 0) + 1
    return render(request, 'moodmusic/index.html', {
        'recent': recent,
        'mood_stats': json.dumps(mood_stats),
        'mood_labels': MOOD_LABELS,
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'moodmusic/register.html', {'form': form})


@login_required
def analyze(request):
    result = None
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        artist = request.POST.get('artist', '').strip()
        if title:
            song, _ = Song.objects.get_or_create(title=title, artist=artist)
            mood, confidence = detect_mood(title, artist)
            log = MoodLog.objects.create(
                user=request.user,
                song=song,
                mood=mood,
                confidence=confidence,
            )
            result = {
                'mood': mood,
                'mood_label': MOOD_LABELS[mood],
                'confidence': int(confidence * 100),
                'song': str(song),
            }
    return render(request, 'moodmusic/analyze.html', {'result': result})


@login_required
def history(request):
    logs = MoodLog.objects.filter(user=request.user).select_related('song')
    return render(request, 'moodmusic/history.html', {'logs': logs})


def tz_view(request):
    tasks_qs = TZTask.objects.all()
    days = {}
    for t in tasks_qs:
        key = (t.day_number, t.date, t.title.split('—')[0].strip() if '—' not in t.title else t.title)
        # group by day_number
        if t.day_number not in days:
            days[t.day_number] = {'date': t.date, 'title': '', 'tasks': []}
        days[t.day_number]['tasks'].append(t)

    # Build days from TZTask titles (day title is stored separately)
    day_titles = {
        1: 'Жобаны баптау', 2: 'Дерекқор', 3: 'Spotify API',
        4: 'ML сервис', 5: 'NLP анализ', 6: 'Эмоция классификаторы',
        7: 'Аутентификация', 8: 'Frontend UI', 9: 'Визуализация',
        10: 'Playlist + Тестілеу', 11: 'Деплой + Презентация',
    }
    for dn, data in days.items():
        data['title'] = day_titles.get(dn, '')

    return render(request, 'moodmusic/tz.html', {'days': dict(sorted(days.items()))})


@csrf_exempt
@require_POST
def chat_api(request):
    try:
        body = json.loads(request.body)
        message = body.get('message', '')
        history_msgs = body.get('history', [])
    except Exception:
        return JsonResponse({'error': 'bad request'}, status=400)

    # Получаем API ключ из переменной окружения
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        return JsonResponse({
            'reply': '❌ Ошибка: API ключ не установлен. Установите переменную окружения ANTHROPIC_API_KEY.'
        })

    system_prompt = f"""Сен MoodMusic Analyzer жобасының AI ассистентісің.
Бұл жоба — музыка арқылы көңіл-күйді анықтайтын веб-жүйе.
Команда: Данияр (Backend), Тамерлан (ML), Әділхан (Frontend).

Толық ТЗ:
{TZ_MARKDOWN}

Қазақ, орыс немесе ағылшын тілінде жауап бер — пайдаланушы қай тілде сұраса, сол тілде жауап бер.
Код мысалдары берген кезде нақты, жұмыс жасайтын код жаз.
Қысқа және нақты жауаптар бер."""

    messages = history_msgs + [{'role': 'user', 'content': message}]

    payload = json.dumps({
        'model': 'claude-sonnet-4-20250514',
        'max_tokens': 1000,
        'system': system_prompt,
        'messages': messages,
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://api.anthropic.com/v1/messages',
        data=payload,
        headers={
            'Content-Type': 'application/json',
            'x-api-key': api_key,
            'anthropic-version': '2023-06-01',
        },
        method='POST'
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
            reply = data['content'][0]['text']
            return JsonResponse({'reply': reply})
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        return JsonResponse({
            'reply': f'API қатесі {e.code}. Деталь: {error_body[:200]}'
        })
    except Exception as e:
        return JsonResponse({
            'reply': f'Қате: {str(e)}'
        })
