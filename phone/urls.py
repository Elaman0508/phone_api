from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PhoneVeiwSet


router = DefaultRouter()
router.register(r'phones', PhoneVeiwSet)

urlpatterns = [
    path('', include(router.urls))
]