from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router for the ViewSets (Events, Complaints, Classifieds)
# Note: We do NOT register 'helpers' here anymore because it uses APIView
router = DefaultRouter()
router.register(r'events', views.EventViewSet)
router.register(r'complaints', views.ComplaintViewSet)
router.register(r'classifieds', views.ClassifiedViewSet)

urlpatterns = [
    # 1. URLs for the automatic ViewSets (Events, Complaints, Classifieds)
    path('', include(router.urls)),

    # 2. Manual URLs for the Class-Based Views (Helpers)
    # List & Create (GET, POST)
    path('helpers/', views.HelperListAPI.as_view(), name='helper-list-api'),
    
    # Detail, Update & Delete (GET, PATCH, DELETE)
    path('helpers/<int:pk>/', views.HelperDetailAPI.as_view(), name='helper-detail-api'),
]