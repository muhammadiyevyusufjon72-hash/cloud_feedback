from django.db import models

class Taklif(models.Model):
    KATEGORIYALAR = [
        ('talim', '📚 O‘quv jarayoni'),
        ('it', '💻 IT va Texnologiya'),
        ('tadbir', '🎉 Tadbirlar va Klublar'),
        ('boshqa', '💡 Boshqa taklif'),
    ]

    ism = models.CharField(max_length=200)
    guruh = models.CharField(max_length=40)
    kategoriya = models.CharField(max_length=20, choices=KATEGORIYALAR, default='talim')
    matn = models.TextField()
    likes = models.PositiveIntegerField(default=0)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ism} ({self.guruh}) - {self.get_kategoriya_display()}"
