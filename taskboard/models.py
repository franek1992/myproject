from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=255, verbose_name="Treść zadania")
    completed = models.BooleanField(default=False, verbose_name="Ukończone")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Data utworzenia")

    class Meta:
        ordering = ['-created_at', '-id']
        verbose_name = "Zadanie"
        verbose_name_plural = "Zadania"

    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.title}"