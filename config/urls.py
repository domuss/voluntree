from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include("apps.user.urls")),
    path('', include("apps.social.urls")),
    path('', include("apps.core.urls")),
    path('organization/', include("apps.organization.urls"))
]
