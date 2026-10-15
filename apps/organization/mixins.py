from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class OrganizationRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return hasattr(self.request.user, "organization")
