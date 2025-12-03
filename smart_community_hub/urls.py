from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Residents app handles the Homepage
    path('hub', include('residents.urls')),
    
    # We will fill these in Step 4, but we declare them now
    path('events/', include('events.urls')),
    path('complaints/', include('complaints.urls')),
    path('classifieds/', include('classifieds.urls')),
    path('helpers/', include('helpers.urls')),
    
    path('api/', include('api.urls')), 
    path('api-auth/', include('rest_framework.urls')),  # DRF Login/Logout
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)