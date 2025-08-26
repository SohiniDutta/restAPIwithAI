from django.db import models

# Create your models here.
class studentList(models.Model):
    age  =models.IntegerField()
    name =models.CharField(max_length=256)

    def __str__(self):
        return self.name