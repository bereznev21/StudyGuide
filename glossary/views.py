from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_GET, require_http_methods

from .services import calculate_stats, search_terms, validate_term
from .storage import add_term, read_terms


@require_GET
def home(request):
    return render(request, "glossary/home.html")


@require_GET
def term_list(request):
    query = request.GET.get("q", "").strip()
    context = {
        "terms": search_terms(read_terms(), query),
        "query": query,
        "added": request.GET.get("added") == "1",
    }
    return render(request, "glossary/term_list.html", context)


@require_http_methods(["GET", "POST"])
def term_add(request):
    form_data = {"term": "", "definition": ""}
    errors = {}
    status = 200

    if request.method == "POST":
        form_data = {
            "term": request.POST.get("term", ""),
            "definition": request.POST.get("definition", ""),
        }
        cleaned, errors = validate_term(**form_data)
        if not errors:
            add_term(**cleaned)
            # Перенаправление после POST: обновление страницы не повторит отправку.
            return redirect(reverse("term_list") + "?added=1")
        status = 400

    context = {"form_data": form_data, "errors": errors}
    return render(request, "glossary/term_form.html", context, status=status)


@require_GET
def stats(request):
    context = calculate_stats(read_terms())
    return render(request, "glossary/stats.html", context)
