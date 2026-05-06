from django.shortcuts import render,HttpResponse

# Create your views here.
def home(request):
    return render(request, 'base/base.html')


def apply_pension(request):
    return render(request, 'base/apply-pension.html')