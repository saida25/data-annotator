from django.urls import path, include
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register('datasets', views.DatasetViewSet)
router.register('images', views.ImageViewSet)
router.register('labels', views.LabelViewSet)
router.register('annotations', views.AnnotationViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('annotate/<int:pk>/', views.annotate_view, name='annotate'),
]
