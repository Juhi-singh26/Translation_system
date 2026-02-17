from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Document, TranslationSegment, TranslationVersion
from deep_translator import GoogleTranslator
import diff_match_patch as dmp_module

def editor_view(request, doc_id=None):
    
    all_docs = Document.objects.all().order_by('-created_at')
    
    context = {
        'all_docs': all_docs,
        'source_text': "",
        'target_text': "",
        'seg_id': "",
        'current_doc_id': doc_id
    }

    if doc_id:
       
        doc = get_object_or_404(Document, id=doc_id)
        segment = doc.segments.first()
        latest_version = segment.versions.first()
        
        context.update({
            'source_text': segment.source_sentence,
            'target_text': latest_version.corrected_text if latest_version else segment.machine_translation,
            'seg_id': segment.id
        })
        
    return render(request, 'translator/editor.html', context)

def translate_text(request):
    if request.method == "POST":
        text = request.POST.get('text')
        try:
            
            translated_hindi = GoogleTranslator(source='auto', target='hi').translate(text)
            
           
            doc = Document.objects.create(title=text[:30], original_text=text)
            seg = TranslationSegment.objects.create(
                document=doc, 
                source_sentence=text, 
                machine_translation=translated_hindi
            )
            
            return JsonResponse({
                'translated_text': translated_hindi, 
                'segment_id': seg.id, 
                'doc_id': doc.id
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

def save_correction(request):
    if request.method == "POST":
        seg_id = request.POST.get('segment_id')
        user_text = request.POST.get('edited_text')
        segment = TranslationSegment.objects.get(id=seg_id)
        
        
        dmp = dmp_module.diff_match_patch()
        diffs = dmp.diff_main(segment.machine_translation, user_text)
        word_changes = len([d for d in diffs if d[0] != 0]) # Word count changed

        
        version = TranslationVersion.objects.create(
            segment=segment,
            user=request.user if request.user.is_authenticated else None,
            corrected_text=user_text,
            word_changes=word_changes
        )
        return JsonResponse({'status': 'Saved', 'doc_id': segment.document.id})

def history_view(request, doc_id):
    doc = get_object_or_404(Document, id=doc_id)
    versions = TranslationVersion.objects.filter(segment__document=doc).order_by('-timestamp')
    return render(request, 'translator/history.html', {'doc': doc, 'versions': versions})