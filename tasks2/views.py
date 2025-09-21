from django.shortcuts import render


# Create your views here.
def task(request):
    return render(request, 'resources/tasks2templete.html',{'t2t': '15 done'})
