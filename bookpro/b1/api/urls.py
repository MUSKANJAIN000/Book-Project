from b1.api import views
from django.urls import path,include
from rest_framework.routers import DefaultRouter

router=DefaultRouter()

router.register('book',views.bookViewSet,basename='book')

urlpatterns = [
    path('',include(router.urls)),
]