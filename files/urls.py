from django.urls import path, include
from . import views

app_name = 'main'

urlpatterns = [
    path('files', views.home, name='main'),
    path('filelist', views.file_list, name='file_list'),
    path('upload/', views.upload_file, name='upload_file'),
    path('download/<int:file_id>/', views.download_file, name='download_file'),
    path('logout/', views.logout_view, name='logout'),
]