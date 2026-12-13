
from rest_framework.routers import DefaultRouter
from .views import LaboratorioViewSet, ReservaViewSet


# Aqui estou registrando as rotas para acessar os laboratórios e as reservas.
router = DefaultRouter()
router.register(r'laboratorios', LaboratorioViewSet)
router.register(r'reservas', ReservaViewSet)

urlpatterns = router.urls
