from django.db import models
from django.contrib.auth.models import User

class Document(models.Model):
    title = models.CharField(max_length=255)
    original_text = models.TextField() # Raw original text
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class TranslationSegment(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='segments')
    source_sentence = models.TextField()
    machine_translation = models.TextField() # Initial machine-translated text
    order = models.IntegerField(default=1)

class TranslationVersion(models.Model):
    segment = models.ForeignKey(TranslationSegment, on_delete=models.CASCADE, related_name='versions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    corrected_text = models.TextField() # User-edited text
    word_changes = models.IntegerField(default=0) # Total count of words changed
    timestamp = models.DateTimeField(auto_now_add=True) # Time of edit

    class Meta:
        ordering = ['-timestamp']