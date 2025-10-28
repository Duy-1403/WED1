from django.shortcuts import HttpResponse

def home(request):
    return HttpResponse("Xin chào, đây là trang vận tải")
