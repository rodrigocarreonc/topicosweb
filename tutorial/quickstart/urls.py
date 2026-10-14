from rest_framework.routers import DefaultRouter
from .views import AlumnoViewSet, CarreraViewSet, MateriaViewSet, InscripcionViewSet, CardViewSet

router = DefaultRouter()
router.register(r"alumnos", AlumnoViewSet)
router.register(r"carreras", CarreraViewSet)
router.register(r"materias", MateriaViewSet)
router.register(r"inscripciones", InscripcionViewSet)
router.register(r"card", CardViewSet)

urlpatterns = router.urls