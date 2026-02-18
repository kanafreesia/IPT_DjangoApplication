from django.shortcuts import render, redirect
from .models import TextRecord

def add_record(request):
    if request.method == 'POST':
        content = request.POST.get('content', '')
        if content:
            TextRecord.objects.create(content=content)
            return render(request, 'base/success.html', {'content': content})
    return render(request, 'base/add.html')

def show_records(request):
    records = TextRecord.objects.all()
    return render(request, 'base/show.html', {'records': records})


