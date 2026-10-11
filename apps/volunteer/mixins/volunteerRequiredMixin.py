from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class VolunteerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return hasattr(self.request.user, "volunteer")