from urllib.parse import urlsplit, urlunsplit

from django import template
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme


register = template.Library()


@register.simple_tag(takes_context=True)
def back_url(context, view_name, *args):
    """Retorna à origem interna; acessos diretos usam o destino padrão da tela."""
    fallback = reverse(view_name, args=args)
    request = context.get("request")
    if request is None:
        return fallback
    referrer = request.META.get("HTTP_REFERER", "")
    if not url_has_allowed_host_and_scheme(
        referrer, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return fallback
    try:
        parts = urlsplit(referrer)
    except ValueError:
        return fallback
    if (not parts.path.startswith("/") or parts.path.startswith("//")
            or parts.path == request.path):
        return fallback
    target = urlunsplit(("", "", parts.path, parts.query, parts.fragment))
    # Revalida após remover o host: /\\outro-host não pode virar //outro-host.
    if not url_has_allowed_host_and_scheme(
        target, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return fallback
    return target
