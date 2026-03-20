from django.shortcuts import render

# Create your views here.
def indexStatic(request):
    return render (request,'indexStatic.html')