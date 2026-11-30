import logging

from django.db import DatabaseError
from django.shortcuts import render


logger = logging.getLogger(__name__)


class LoadingErrorMixin:
    """Falhas de consulta não são listas vazias nem respostas de sucesso."""

    def get(self, request, *args, **kwargs):
        try:
            response = super().get(request, *args, **kwargs)
            if hasattr(response, "render"):
                response.render()
            return response
        except DatabaseError:
            logger.exception("Falha ao carregar página")
            return render(request, "core/loading_error.html", status=503)


class SafePaginationMixin:
    def paginate_queryset(self, queryset, page_size):
        paginator = self.get_paginator(queryset, page_size, allow_empty_first_page=True)
        page = paginator.get_page(self.request.GET.get("page", 1))
        return paginator, page, page.object_list, page.has_other_pages()


class NameOrderingMixin:
    name_field = "name"

    def get_name_ordering(self):
        self.order = "desc" if self.request.GET.get("order") == "desc" else "asc"
        prefix = "-" if self.order == "desc" else ""
        return (f"{prefix}{self.name_field}", f"{prefix}pk")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["order"] = self.order
        return context
