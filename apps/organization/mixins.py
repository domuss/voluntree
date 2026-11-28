from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class OrganizationRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return hasattr(self.request.user, "organization")


class OwnOrganizationProfileRequiredMixin(OrganizationRequiredMixin):
    def test_func(self):
        return super().test_func() and self.request.user.pk == self.kwargs["pk"]
