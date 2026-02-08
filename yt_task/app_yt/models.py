from django.db import models

class vid(models.Model):
    uid = models.CharField(max_length=10)
    title = models.TextField()
    thumbnail = models.ImageField(upload_to="thumbnails/")
    likes = models.IntegerField()

class comment(models.Model):
    uid = models.CharField(max_length=10)
    cmt = models.TextField()
