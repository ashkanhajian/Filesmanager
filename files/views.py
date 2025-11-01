from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from .models import File
from .forms import FileUploadForm
from django.contrib.auth import logout
from django.core.files.storage import FileSystemStorage
# Create your views here.
@login_required
def file_list(request):
    files = File.objects.filter(owner=request.user)
    return render(request, 'main/list.html', {'files': files})

@login_required
def upload_file(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            file_instance = form.save(commit=False)
            file_instance.owner = request.user
            file_instance.save()
            return redirect('files:file_list')
    else:
        form = FileUploadForm()
    return render(request, 'main/upload.html',{'form': form})

@login_required

def download_file(request, file_id):
    try:
        file = File.objects.get(id=file_id)
        return FileResponse(file.file.open('rb'), as_attachment=True)
    except File.DoesNotExist:
        raise Http404('File does not exist')

def home(request):
    if request.user.is_authenticated:
        return redirect('main:file_list')
    return render(request, 'main/home.html')

def logout_view(request):
    logout(request)
    return redirect('login')