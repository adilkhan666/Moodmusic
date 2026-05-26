from django import template

register = template.Library()

MOOD_EMOJIS = {
    'happy': '😊',
    'sad': '😢',
    'aggressive': '😤',
    'calm': '😌',
    'anxious': '😰',
    'romantic': '❤️',
}

@register.filter
def mood_emoji(mood):
    """Конвертирует mood в эмодзи"""
    return MOOD_EMOJIS.get(mood, '🎵')
