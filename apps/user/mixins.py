from django.conf import settings
from django.shortcuts import redirect

class AnonymousRequiredMixin:
    redirect_to = None

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect(self.redirect_to or settings.LOGIN_REDIRECT_URL)
        return super().dispatch(request, *args, **kwargs)