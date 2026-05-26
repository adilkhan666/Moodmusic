from django.db import models
from django.contrib.auth.models import User


class Song(models.Model):
    title = models.CharField(max_length=255)
    artist = models.CharField(max_length=255, blank=True)
    spotify_url = models.URLField(blank=True)
    duration = models.IntegerField(default=0, help_text="seconds")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.artist} — {self.title}" if self.artist else self.title


class MoodLog(models.Model):
    MOOD_CHOICES = [
        ('happy', '😊 Қуаныш'),
        ('sad', '😢 Қайғы'),
        ('aggressive', '😤 Энергия'),
        ('calm', '😌 Тыныштық'),
        ('anxious', '😰 Мазасыздық'),
        ('romantic', '❤️ Романтика'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mood_logs')
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name='mood_logs')
    mood = models.CharField(max_length=20, choices=MOOD_CHOICES)
    confidence = models.FloatField(default=0.0, help_text="0.0 to 1.0")
    notes = models.TextField(blank=True)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-analyzed_at']

    def __str__(self):
        return f"{self.user.username} | {self.song} | {self.mood}"

    def confidence_percent(self):
        return int(self.confidence * 100)

    def get_mood_emoji(self):
        emojis = {'happy': '😊', 'sad': '😢', 'aggressive': '😤', 'calm': '😌', 'anxious': '😰', 'romantic': '❤️'}
        return emojis.get(self.mood, '🎵')


class TZTask(models.Model):
    date = models.CharField(max_length=10)  # "19.05"
    day_number = models.IntegerField()
    title = models.CharField(max_length=255)
    is_done = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['day_number', 'order']

    def __str__(self):
        return f"{self.date}: {self.title}"
