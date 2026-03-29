import random

from .models import Quote


def get_random_quote(language=None):
    qs = Quote.objects.filter(is_active=True)

    if language:
        qs = qs.filter(language=language)

    count = qs.count()
    if count == 0:
        return None

    random_index = random.randint(0, count - 1)
    return qs[random_index]