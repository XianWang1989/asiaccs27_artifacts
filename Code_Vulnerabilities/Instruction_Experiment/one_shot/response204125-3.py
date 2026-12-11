# media/models.py

from django.db import models

class Video(models.Model):
    title = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)
    url = models.URLField()
    
    def __str__(self):
        return self.title
