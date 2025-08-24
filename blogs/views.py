from django.shortcuts import render
from .models import Blog
# Create your views here.
def index(request):
    blogs = Blog.objects.all()
    context = {
        'blogs':blogs
    }
    return render(request,'index.html',context)


def blogs(request):
    blogs = Blog.objects.all()
    context = {
        'blogs':blogs
    }
    return render(request,'blogs.html',context)


def details(request,pk):
    blog = Blog.objects.get(id=pk)
    context = {
        'blog':blog
    }
    return render(request,'details.html',context)