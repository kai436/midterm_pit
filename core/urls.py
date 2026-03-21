from django.contrib import admin
from django.urls import path
from api_v1.views import UnifiedAPIView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    

    path('api/v1/country-weather-summary/', UnifiedAPIView.as_view(), name='unified-api'),

  
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]