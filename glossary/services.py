"""Проверка ввода форм. Функции не обращаются к базе данных."""

TOPIC_NAME_MAX_LENGTH = 80
TERM_MAX_LENGTH = 100
DEFINITION_MAX_LENGTH = 1000


def clean_text(value):
    """Приводит переносы строк к одному символу и убирает пробелы по краям."""
    return value.replace("\r\n", "\n").replace("\r", "\n").strip()


def _check_fields(values, rules):
    cleaned = {field: clean_text(values[field]) for field, _, _ in rules}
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


def validate_topic_name(name):
    """Возвращает (очищенные значения, словарь ошибок по полям)."""
    return _check_fields(
        {"name": name}, (("name", "Название темы", TOPIC_NAME_MAX_LENGTH),)
    )


def validate_term_fields(term, definition):
    """Проверяет текстовые поля термина. Возвращает (значения, ошибки)."""
    return _check_fields(
        {"term": term, "definition": definition},
        (
            ("term", "Термин", TERM_MAX_LENGTH),
            ("definition", "Определение", DEFINITION_MAX_LENGTH),
        ),
    )


def parse_topic_id(raw):
    """Преобразует topic_id в положительное целое. None, если не получилось."""
    raw = raw.strip()
    if not (raw.isascii() and raw.isdigit()):
        return None
    value = int(raw)
    return value if value > 0 else None
