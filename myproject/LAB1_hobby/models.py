from django.db import models


class Photo(models.Model):
    title = models.CharField(max_length=150, verbose_name="Tytuł")
    description = models.TextField(verbose_name="Opis")
    camera_model = models.CharField(max_length=120, blank=True, verbose_name="Sprzęt / obiektyw")
    photo_date = models.DateField(verbose_name="Data wykonania")
    image_filename = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Nazwa pliku w images/"
    )
    is_featured = models.BooleanField(default=False, verbose_name="Wyróżnione")

    class Meta:
        ordering = ['-photo_date', '-id']
        verbose_name = "Zdjęcie"
        verbose_name_plural = "Zdjęcia"

    def __str__(self):
        status = "★" if self.is_featured else "•"
        return f"{status} {self.title} ({self.photo_date})"