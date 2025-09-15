from django.db import models

class Categoria(models.Model):
    titulo  = models.CharField(max_length=100 {blank=True, null=True})