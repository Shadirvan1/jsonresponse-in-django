from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.


def home(request):
    id1 = request.GET.get('id1')
    id2 =  request.GET.get('id2')
    num = int(id1)
    num1 = int(id2)
    data  = num * num1

    data1 = {
        "data" : data,
    }

    return JsonResponse(data1,status=201)
