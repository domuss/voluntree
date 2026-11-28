from django import template

register = template.Library()


@register.filter
def exclude_connected(providers, accounts):
    """Oferece só provedores ainda não vinculados à conta consultada."""
    connected = {account.provider for account in accounts}
    return [provider for provider in providers if provider.sub_id not in connected]
