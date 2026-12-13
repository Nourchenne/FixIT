"""Routes principales du projet FixIT."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('comptes/', include('django.contrib.auth.urls')),
    path('documents/', include('documents.urls')),
    path('tickets/', include('tickets.urls')),
    path('', include('assistant.urls')),
]
