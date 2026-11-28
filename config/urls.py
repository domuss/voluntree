from django.contrib import admin
from django.urls import path, include
from allauth.account.decorators import secure_admin_login

admin.site.login = secure_admin_login(admin.site.login)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include("apps.user.urls")),
    path('accounts/', include("allauth.urls")),
    path('', include("apps.social.urls")),
    path('', include("apps.core.urls")),
    path('event/', include("apps.organization.urls.event")),
    path('volunteer/', include("apps.volunteer.urls"))
]
