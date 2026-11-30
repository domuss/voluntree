from .models import User


def connected_accounts(account, direction):
    """Uma única definição de vínculo para totais e listas de contas disponíveis."""
    lookup = "followers__follower" if direction == "following" else "following__followed"
    return User.objects.filter(is_active=True, **{lookup: account}).distinct()


def connection_totals(account):
    return {
        "following_count": connected_accounts(account, "following").count(),
        "followers_count": connected_accounts(account, "followers").count(),
    }
