from django.contrib import admin
from .models import Document, TranslationSegment, TranslationVersion

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    
    list_display = ('title', 'created_at') 

@admin.register(TranslationSegment)
class SegmentAdmin(admin.ModelAdmin):
    list_display = ('source_sentence', 'document', 'order')

@admin.register(TranslationVersion)
class VersionAdmin(admin.ModelAdmin):
   
    list_display = ('segment', 'user', 'word_changes', 'timestamp')
    list_filter = ('user', 'timestamp')