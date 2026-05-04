from django.db import models
from django.contrib.auth.models import User

class Decision(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title



class Option(models.Model):
    decision = models.ForeignKey(Decision, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Factor(models.Model):
    decision = models.ForeignKey(Decision, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    weight = models.IntegerField()

    def __str__(self):
        return self.name
    
class Score(models.Model):
    option = models.ForeignKey(Option, on_delete=models.CASCADE)
    factor = models.ForeignKey(Factor, on_delete=models.CASCADE)
    value = models.IntegerField()

