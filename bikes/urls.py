# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import BikeViewSet
# from django.conf import settings
# from django.conf.urls.static import static

# router = DefaultRouter()
# router.register(r'bikes', BikeViewSet, basename='bike')

# urlpatterns = [
#     path('api/', include(router.urls)),  # URL will be: /api/bikes/
    
# ]

# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from rest_framework.routers import DefaultRouter
from .views import BikeViewSet
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r'', BikeViewSet, basename='bike')  # '' because project urls.py will add /api/bikes/

urlpatterns = [
    path('', include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
