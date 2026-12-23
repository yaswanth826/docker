from django.http import HttpResponse
from django.urls import path

def home(request):
    return HttpResponse('Django is running inside Docker!')

urlpatterns = [path('', home)]
