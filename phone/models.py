from django.db import models

class Phone(models.Model):
    brand = models.CharField(max_length=55)
    model = models.CharField(max_length=55)
    price = models.CharField(max_length=55)
    img = models.ImageField(upload_to='phone/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.brand

