from django.core.management.base import BaseCommand
from annotations.models import Annotation
import csv

class Command(BaseCommand):
    help = 'Export annotations to CSV'

    def add_arguments(self, parser):
        parser.add_argument('path', type=str, help='Output CSV file path')

    def handle(self, *args, **options):
        path = options['path']
        qs = Annotation.objects.select_related('image','label').all()
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['image_filename','label','x','y','width','height'])
            for ann in qs:
                writer.writerow([ann.image.filename, ann.label.name, ann.x, ann.y, ann.width, ann.height])
        self.stdout.write(self.style.SUCCESS(f'Exported {qs.count()} annotations to {path}'))
