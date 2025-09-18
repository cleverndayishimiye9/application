
from django.urls import path
from .views import JobListCreateView, CategoryListView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('jobs/', JobListCreateView.as_view(), name='job-list'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
