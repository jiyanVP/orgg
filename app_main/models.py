from uuid import uuid4

from django.db import models


class Category(models.Model):
    name = models.CharField(verbose_name='Kategoriya nomi', max_length=100)

    def __str__(self):
        return self.name

class Products(models.Model):
    id = models.UUIDField(verbose_name='ID', primary_key=True, unique=True, editable=False, default=uuid4)
    name = models.CharField(verbose_name="Mahsulot nomi", max_length=100)
    price = models.DecimalField(verbose_name='Mahsulot narxi', max_digits=12, decimal_places=2)
    image = models.ImageField(verbose_name='Mahsulot rasmi')
    description = models.TextField(verbose_name='Mahsulot tarifi' )
    in_stock = models.IntegerField(verbose_name='Ombordagi soni', default=1)
    category = models.ForeignKey(verbose_name='Mahsulot kategoriyasi', to=Category, on_delete=models.PROTECT)

    def __str__(self):
        return self.name
