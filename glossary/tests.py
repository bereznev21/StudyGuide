from glossary.services import validate_term_fields


def test_valid_term_and_definition_are_accepted():
    cleaned, errors = validate_term_fields(
        "  Меркурий  ", "  Ближайшая к Солнцу планета.  "
    )
    assert errors == {}
    assert cleaned == {"term": "Меркурий", "definition": "Ближайшая к Солнцу планета."}


def test_empty_term_and_empty_definition_are_rejected():
    _, errors = validate_term_fields("", "Определение")
    assert "term" in errors and "definition" not in errors

    _, errors = validate_term_fields("Термин", "   ")
    assert "definition" in errors and "term" not in errors


def test_topic_add_page_returns_form(client):
    response = client.get("/topics/add/")
    assert response.status_code == 200
    assert "<form" in response.content.decode()
