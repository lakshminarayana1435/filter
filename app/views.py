from django.shortcuts import render

# Create your views here.




def filter(request):
    d = {'data':'HI THIS IS FILTER CONcept'}
    return render(request,'filter.html',d)
   
