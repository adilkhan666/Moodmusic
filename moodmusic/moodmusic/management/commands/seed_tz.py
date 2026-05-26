from django.core.management.base import BaseCommand
from moodmusic.models import TZTask

TASKS = [
    (1, '19.05', [
        'Git репозиторий жасау, команда мүшелерін қосу',
        'React жобасын инициализациялау (Vite)',
        'Node.js + Express серверін жасау',
        'Папка структурасы: /frontend, /backend, /ml',
    ]),
    (2, '20.05', [
        'PostgreSQL орнату (Railway)',
        'Кестелер жасау: users, songs, mood_logs',
        'Prisma ORM баптау + .env файлы',
        'Бэктен дерекқорға қосылуды тексеру (/health endpoint)',
    ]),
    (3, '21.05', [
        'Spotify Developer Dashboard-та app тіркеу',
        'OAuth 2.0 аутентификациясын жүзеге асыру',
        '/api/spotify/track endpoint жасау',
        'Audio features алу: tempo, energy, valence, danceability',
    ]),
    (4, '22.05', [
        'Python FastAPI жобасын жасау',
        'librosa орнату, аудио файлды талдау',
        'BPM, тональдылық, спектрограмма шығару',
        '/analyze endpoint жасау (аудио → JSON)',
    ]),
    (5, '23.05', [
        'HuggingFace transformers орнату',
        'Sentiment analysis моделін таңдау (distilbert)',
        'Lyrics API (Genius API) интеграциясы',
        'Мәтіннен эмоция тегін шығару функциясы',
    ]),
    (6, '24.05', [
        'Аудио features + NLP нәтижесін біріктіру',
        '6 эмоция категориясына классификация',
        'Confidence score есептеу',
        'ML сервисін Node.js бэкпен байланыстыру',
    ]),
    (7, '25.05', [
        'JWT токен негізіндегі тіркелу/кіру жүйесі',
        '/api/auth/register, /api/auth/login endpoints',
        'Парольді bcrypt арқылы шифрлау',
        'Frontend-та login/register беті',
    ]),
    (8, '26.05', [
        'Басты бет дизайны',
        'Музыка жүктеу / сілтеме кіргізу компоненті',
        'Тыңдалу процесінің анимациясы',
        'Эмоция нәтижесін көрсету карточкасы',
    ]),
    (9, '27.05', [
        'Recharts арқылы эмоция диаграммасы',
        'Radar chart: 6 эмоция бойынша профиль',
        'Тыңдалу тарихы кестесі',
        'Responsive дизайн (мобильді нұсқа)',
    ]),
    (10, '28.05', [
        'Эмоцияға сәйкес Spotify playlist іздеу',
        'Ұқсас треттер рекомендация беті',
        '/api/recommendations endpoint',
        'End-to-end тест, error handling',
    ]),
    (11, '29.05', [
        'Docker Compose толық баптау',
        'Vercel (frontend) + Railway (backend/ML) деплой',
        'Финальды end-to-end тест',
        'README.md жазу + GitHub тазалау',
        'Командалық презентация дайындау',
    ]),
]


class Command(BaseCommand):
    help = 'Seed TZ tasks into database'

    def handle(self, *args, **kwargs):
        TZTask.objects.all().delete()
        count = 0
        for day_num, date, tasks in TASKS:
            for i, task_title in enumerate(tasks):
                TZTask.objects.create(
                    day_number=day_num,
                    date=date,
                    title=task_title,
                    order=i,
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f'✅ {count} тапсырма жүктелді!'))
