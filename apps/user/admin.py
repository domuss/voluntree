from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.template.response import TemplateResponse

from .admin_forms import AdminUserChangeForm, AdminUserCreationForm
from .models import User


class ProfileTypeFilter(admin.SimpleListFilter):
    title = "tipo"
    parameter_name = "profile_type"

    def lookups(self, request, model_admin):
        return [("volunteer", "Voluntário"), ("organization", "Organização"),
                ("none", "Sem perfil")]

    def queryset(self, request, queryset):
        if self.value() == "volunteer":
            return queryset.filter(volunteer__isnull=False)
        if self.value() == "organization":
            return queryset.filter(organization__isnull=False)
        if self.value() == "none":
            return queryset.filter(volunteer__isnull=True, organization__isnull=True)
        return queryset


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    form = AdminUserChangeForm
    add_form = AdminUserCreationForm
    list_display = ("name", "email", "profile_type", "is_active")
    list_filter = (ProfileTypeFilter, "is_active")
    search_fields = ("name", "email")
    ordering = ("name", "email")
    actions = ("deactivate_users", "reactivate_users")
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Perfil", {"fields": ("name", "email", "photo_url", "profile_type")}),
        ("Permissões", {"fields": ("is_active", "is_staff", "is_superuser",
                                    "groups", "user_permissions")}),
        ("Datas", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": (
            "name", "email", "username", "profile_type", "cpf", "cnpj",
            "password1", "password2",
        )}),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("volunteer", "organization")

    @admin.display(description="Tipo")
    def profile_type(self, obj):
        types = []
        if hasattr(obj, "volunteer"):
            types.append("Voluntário")
        if hasattr(obj, "organization"):
            types.append("Organização")
        return " / ".join(types) or "Sem perfil"

    def get_readonly_fields(self, request, obj=None):
        # Changes to active status go through the actions, with confirmation.
        return ("profile_type", "is_active", "last_login", "date_joined") if obj else ()

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if not change:
            form.save_profile(obj)

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.action(description="Desativar usuários selecionados", permissions=["change"])
    def deactivate_users(self, request, queryset):
        if request.POST.get("confirm") == "yes":
            count = 0
            for user in queryset.filter(is_active=True):
                user.is_active = False
                user.save(update_fields=["is_active"])
                self.log_change(request, user, "Usuário desativado.")
                count += 1
            self.message_user(request, f"{count} usuário(s) desativado(s).")
            return None
        return TemplateResponse(request, "admin/user/deactivate_confirmation.html", {
            **self.admin_site.each_context(request),
            "title": "Confirmar desativação de usuários",
            "opts": self.model._meta,
            "users": queryset,
            "select_across": request.POST.get("select_across", "0"),
        })

    @admin.action(description="Reativar usuários selecionados", permissions=["change"])
    def reactivate_users(self, request, queryset):
        count = 0
        for user in queryset.filter(is_active=False):
            user.is_active = True
            user.save(update_fields=["is_active"])
            self.log_change(request, user, "Usuário reativado.")
            count += 1
        self.message_user(request, f"{count} usuário(s) reativado(s).")
