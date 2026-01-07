from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    url = models.URLField()
    published_at = models.DateTimeField(auto_now_add=True)
    summary = models.TextField(blank=True, null=True)
    translated_summary = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-published_at']
        verbose_name = "Article"
        verbose_name_plural = "Articles"

    def __str__(self):
        return self.title
