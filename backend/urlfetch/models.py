from django.db import models

class URLFetch(models.Model):
    url = models.URLField(max_length=2000)
    fetched_at = models.DateTimeField(auto_now_add=True)
    content = models.TextField()

    def __str__(self):
        return {self.url}