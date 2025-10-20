from django.urls import path
from . import views

app_name = 'solver'

urlpatterns = [
    # API endpoints
    path('solve/', views.SolveProblemView.as_view(), name='solve_problem'),
    path('ocr/', views.OCRView.as_view(), name='ocr'),
    path('chat/', views.ChatView.as_view(), name='chat'),
    path('export/', views.ExportView.as_view(), name='export'),
    path('graph/', views.GraphView.as_view(), name='graph'),
    
    # Utility endpoints
    path('health-check/', views.health_check, name='health_check'),
    path('sample-problems/', views.sample_problems, name='sample_problems'),
]
