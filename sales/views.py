from django.shortcuts import render, redirect, get_object_or_404
from .models import Record
from .forms import RecordForm

def home(request):
    records = Record.objects.all()
    return render(request,'home.html',{'records':records})

def add_record(request):
    form = RecordForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request,'add_record.html',{'form':form})


def view_record(request, pk):
    record = get_object_or_404(Record, id=pk)
    return render(request,'view_record.html',{'record':record})


def update_record(request, pk):
    current_record = get_object_or_404(Record, id=pk)

    form = RecordForm(request.POST or None, instance=current_record)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request,'update_record.html',{'form':form})


def delete_record(request, pk):
    current_record = get_object_or_404(Record, id=pk)
    current_record.delete()
    return redirect('home')