from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Dataset(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class ImageItem(models.Model):
    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE, related_name='images', null=True, blank=True)
    image = models.ImageField(upload_to='images/')
    filename = models.CharField(max_length=255, blank=True)
    metadata = models.JSONField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.filename and self.image:
            self.filename = self.image.name
        super().save(*args, **kwargs)

    def __str__(self): return self.filename or f"Image {self.pk}"

class Label(models.Model):
    name = models.CharField(max_length=50)
    color = models.CharField(max_length=7, default='#ff0000')
    def __str__(self): return self.name

class Annotation(models.Model):
    image = models.ForeignKey(ImageItem, on_delete=models.CASCADE, related_name='annotations')
    label = models.ForeignKey(Label, on_delete=models.PROTECT)
    # normalized coordinates (0..1)
    x = models.FloatField()
    y = models.FloatField()
    width = models.FloatField()
    height = models.FloatField()
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"{self.label} on {self.image}"
