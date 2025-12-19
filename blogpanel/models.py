from django.db import models
from django.utils import timezone

# Create your models here.
class Category(models.Model):
    catname=models.CharField(max_length=250)
    def __str__(self):
        return self.catname
class Post(models.Model):
    title=models.CharField(max_length=500)
    content=models.TextField()
    datetime_post=models.DateTimeField(default=timezone.now)
    category_name=models.ForeignKey(Category, on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.title


