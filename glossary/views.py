from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_GET, require_http_methods

from .models import Term, Topic
from .services import parse_topic_id, validate_term_fields, validate_topic_name


@require_GET
def home(request):
    return render(request, "glossary/home.html")


@require_GET
def term_list(request):
    context = {
        "terms": Term.objects.select_related("topic").order_by("id"),
        "added": request.GET.get("added") == "1",
    }
    return render(request, "glossary/term_list.html", context)


@require_http_methods(["GET", "POST"])
def topic_add(request):
    form_data = {"name": ""}
    errors = {}
    status = 200

    if request.method == "POST":
        form_data = {"name": request.POST.get("name", "")}
        cleaned, errors = validate_topic_name(**form_data)
        if not errors:
            Topic.objects.create(name=cleaned["name"])
            return redirect(reverse("term_add") + "?topic_added=1")
        status = 400

    context = {"form_data": form_data, "errors": errors}
    return render(request, "glossary/topic_form.html", context, status=status)


@require_http_methods(["GET", "POST"])
def term_add(request):
    form_data = {"term": "", "definition": "", "topic_id": ""}
    errors = {}
    status = 200

    if request.method == "POST":
        form_data = {
            "term": request.POST.get("term", ""),
            "definition": request.POST.get("definition", ""),
            "topic_id": request.POST.get("topic_id", ""),
        }
        cleaned, errors = validate_term_fields(
            form_data["term"], form_data["definition"]
        )
        topic = None
        topic_id = parse_topic_id(form_data["topic_id"])
        if topic_id is None:
            errors["topic_id"] = "Выберите тему из списка."
        else:
            topic = Topic.objects.filter(id=topic_id).first()
            if topic is None:
                errors["topic_id"] = "Выбранной темы не существует."
        if not errors:
            Term.objects.create(
                term=cleaned["term"],
                definition=cleaned["definition"],
                topic=topic,
            )
            return redirect(reverse("term_list") + "?added=1")
        status = 400

    context = {
        "form_data": form_data,
        "errors": errors,
        "topics": Topic.objects.all(),
        "selected_topic_id": form_data["topic_id"].strip(),
        "topic_added": request.GET.get("topic_added") == "1",
    }
    return render(request, "glossary/term_form.html", context, status=status)


@require_GET
def stats(request):
    topic_rows = [
        {"topic": topic, "term_count": Term.objects.filter(topic=topic).count()}
        for topic in Topic.objects.all()
    ]
    context = {
        "topic_count": Topic.objects.count(),
        "term_count": Term.objects.count(),
        "topic_rows": topic_rows,
    }
    return render(request, "glossary/stats.html", context)
