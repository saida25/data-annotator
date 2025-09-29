# Create your views here.
from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from .models import ImageItem, Annotation, Label, Dataset
from .serializers import ImageSerializer, AnnotationSerializer, LabelSerializer, DatasetSerializer
from django.views.decorators.csrf import ensure_csrf_cookie

class DatasetViewSet(viewsets.ModelViewSet):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer

class ImageViewSet(viewsets.ModelViewSet):
    queryset = ImageItem.objects.all()
    serializer_class = ImageSerializer

class LabelViewSet(viewsets.ModelViewSet):
    queryset = Label.objects.all()
    serializer_class = LabelSerializer

class AnnotationViewSet(viewsets.ModelViewSet):
    queryset = Annotation.objects.all()
    serializer_class = AnnotationSerializer

@ensure_csrf_cookie
def annotate_view(request, pk):
    image = get_object_or_404(ImageItem, pk=pk)
    labels = Label.objects.all()
    return render(request, 'annotations/annotate.html', {'image': image, 'labels': labels})
