from django.db import models

class Taklif(models.Model):
    ism = models.CharField(max_length=100)
    guruh = models.CharField(max_length=30)
    matn = models.TextField()
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ism} ({self.guruh})"
