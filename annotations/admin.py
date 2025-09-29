from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Dataset, ImageItem, Label, Annotation

admin.site.register(Dataset)
admin.site.register(ImageItem)
admin.site.register(Label)
admin.site.register(Annotation)
