from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
# Create your views here.
from .forms import NewsForm

def salom(request):
    return HttpResponse("salom dunyo")


def index(request):
    news=News.objects.all()
    cats=Category.objects.all()
    context={
        'news':news,
        'cats':cats,
        'title':"Title"
    }
    return render(request,'index.html',context)



def add_news(request):
    if request.method=='POST':
        print("======================", request.POST)
        form=NewsForm(request.POST, request.FIELS)
        if form.is_valid():
            print("============", form.cleaned_data)
            news=News.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form=NewsForm()
    return render(request, 'add_news.html',{'form':form})

