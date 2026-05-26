# MoodMusic Analyzer — Django жобасы

## PyCharm-да іске қосу

### 1. Виртуальды орта жасау
```
File → Settings → Python Interpreter → Add → Virtualenv Environment → OK
```

### 2. Django орнату
PyCharm терминалында:
```bash
pip install django
```

### 3. Дерекқор миграциясы
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. ТЗ тапсырмаларын жүктеу
```bash
python manage.py seed_tz
```

### 5. Суперпайдаланушы жасау (қосымша)
```bash
python manage.py createsuperuser
```

### 6. Серверді іске қосу
```bash
python manage.py runserver
```

Браузерде ашыңыз: http://127.0.0.1:8000

---

## AI Chat баптау (қосымша)

`moodmusic/views.py` файлында Anthropic API кілтін қосыңыз:

```python
req = urllib.request.Request(
    'https://api.anthropic.com/v1/messages',
    data=payload,
    headers={
        'Content-Type': 'application/json',
        'x-api-key': 'YOUR_ANTHROPIC_API_KEY_HERE',  # ← осы жерге
        'anthropic-version': '2023-06-01'
    },
    method='POST'
)
```

---

## Жоба структурасы
```
moodmusic/
├── manage.py
├── requirements.txt
├── db.sqlite3          (автоматты жасалады)
├── static/css/main.css
├── templates/moodmusic/
│   ├── base.html
│   ├── index.html
│   ├── analyze.html
│   ├── history.html
│   ├── tz.html
│   ├── login.html
│   └── register.html
└── moodmusic/
    ├── settings.py
    ├── urls.py
    ├── views.py
    ├── models.py
    └── management/commands/seed_tz.py
```

## Беттер
- `/` — Басты бет
- `/analyze/` — Музыка анализі
- `/history/` — Тыңдалу тарихы
- `/tz/` — ТЗ + AI Ассистент
- `/admin/` — Django Admin
