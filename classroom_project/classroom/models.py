from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    grade = models.IntegerField()
    passed = models.BooleanField()

    def __str__(self):
        return self.name
