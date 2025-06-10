from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from agroscanapi import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('auth_app.urls')),
    path('api/plantes/', include('plantes.urls')),
    path('api/garden/', include('garden_app.urls')),
    path('api/diagnostics/', include('diagnostic_app.urls')),
    path('api/diseases/', include('disease_app.urls')),
    path('api/predictions/', include('prediction_app.urls')),
    path('api/plant-images/', include('plantimage_app.urls')),
    path('api/treatments/', include('treatment_app.urls')),
    path('api/weather/', include('weather.urls')),
    path('', include('scan_app.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

