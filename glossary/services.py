"""Логика справочника, не зависящая от HTTP: проверка ввода, поиск, статистика."""

TERM_MAX_LENGTH = 100
DEFINITION_MAX_LENGTH = 1000


def clean_text(value):
    """Приводит переносы строк к одному символу и убирает пробелы по краям."""
    return value.replace("\r\n", "\n").replace("\r", "\n").strip()


def validate_term(term, definition):
    """Возвращает очищенные значения и словарь ошибок по полям."""
    cleaned = {
        "term": clean_text(term),
        "definition": clean_text(definition),
    }
    rules = (
        ("term", "Термин", TERM_MAX_LENGTH),
        ("definition", "Определение", DEFINITION_MAX_LENGTH),
    )
    errors = {}
    for field, label, max_length in rules:
        length = len(cleaned[field])
        if length == 0:
            errors[field] = f"Заполните поле «{label}»."
        elif length > max_length:
            errors[field] = (
                f"Поле «{label}»: не более {max_length} символов, "
                f"сейчас {length}."
            )
    return cleaned, errors


def search_terms(terms, query):
    """Ищет подстроку в названии термина без учёта регистра."""
    needle = query.strip().casefold()
    if not needle:
        return terms
    return [item for item in terms if needle in item["term"].casefold()]


def calculate_stats(terms):
    """Число записей и среднее число слов в определении."""
    count = len(terms)
    if count == 0:
        return {"count": 0, "average_words": 0}
    words = sum(len(item["definition"].split()) for item in terms)
    return {"count": count, "average_words": round(words / count, 1)}
