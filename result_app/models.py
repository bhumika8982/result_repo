from django.db import models

class StudentResult(models.Model):
    roll = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=50)
    sub1 = models.IntegerField()
    sub2 = models.IntegerField()
    sub3 = models.IntegerField()
    total = models.IntegerField()
    percentage = models.FloatField()
    grade = models.CharField(max_length=2)

    def __str__(self):
        return self.name


# Create your models here.
