from django.contrib import admin
from .models import Photo


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'camera_model', 'photo_date', 'is_featured')
    list_filter = ('is_featured', 'photo_date')
    search_fields = ('title', 'description', 'camera_model')