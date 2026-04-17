from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100)
    total_topics = models.IntegerField()

    def __str__(self):
        return self.name


class StudyPlan(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    topic = models.CharField(max_length=200)
    date = models.DateField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.topic