from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UsuarioViewSet, MeView

router = DefaultRouter()
router.register('usuarios', UsuarioViewSet, 'usuarios')

urlpatterns = [
    path('me/', MeView.as_view(), name='me'),
] + router.urls