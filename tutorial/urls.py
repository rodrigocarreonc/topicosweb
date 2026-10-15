from django.contrib import admin
from django.templatetags import static
from django.urls import include, path
from rest_framework import routers

from tutorial import settings
from django.conf import settings
from django.conf.urls.static import static

from .quickstart.models import Alumno, Carrera, Materia, Inscripcion
from .quickstart.serializers import AlumnoSerializer, CarreraSerializer, MateriaSerializer, InscripcionSerializer, RegisterSerializer
from .quickstart.views import ObtainAuthToken, CustomAuthToken

from .quickstart.views import me, CardViewSet

from django.urls import re_path
from django.views.static import serve

from tutorial.quickstart import views

router = routers.DefaultRouter()
router.register(r"users", views.UserViewSet)
router.register(r"groups", views.GroupViewSet)

router.register(r"cards", views.CardViewSet)

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include(router.urls)),
    path("api/", include("tutorial.quickstart.urls")),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
    path("api-token-auth/", views.CustomAuthToken.as_view(), name="api-token-auth"),
    path("register/", views.RegisterView.as_view(), name="register"),
    path("me/", me, name="me"),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('reset-token/', views.ResetTokenView.as_view(), name='reset-token'),
]

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {
        'document_root': settings.MEDIA_ROOT,
    }),
]