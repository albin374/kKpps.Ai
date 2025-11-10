from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload_page, name='upload_page'),
    path('reports/', views.reports_page, name='reports_page'),
    path('api/conversations/', views.upload_conversation, name='upload_conversation'),
    path('api/analyse/<int:conversation_id>/', views.analyze_conversation, name='analyze_conversation'),
    path('api/reports/', views.list_analyses, name='list_analyses'),
    path('api/reports/<int:analysis_id>/', views.get_analysis, name='get_analysis'),
]