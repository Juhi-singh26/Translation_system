from django.contrib import admin
from django.urls import path
from translator import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.editor_view, name='editor'),
    path('editor/<int:doc_id>/', views.editor_view, name='load_editor'), # History Traversal
    path('translate/', views.translate_text),
    path('save-correction/', views.save_correction),
    path('history/<int:doc_id>/', views.history_view, name='history'),
]