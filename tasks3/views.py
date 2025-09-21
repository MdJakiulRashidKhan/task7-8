from django.shortcuts import render


# Create your views here.
def task(request):
    task_value = 20 
    task_str = "20 done"
    task_status = "In Progress"
    task_list = [5, 10, 15, 20, 25]
    task_dict = {'task1': 'Completed', 'task2': 'Pending', 'task3': 'In Progress'}
    context = {
        't3t': task_str,
        'task_value': task_value,
        'task_status': task_status,
        'task_list': task_list,
        'task_dict': task_dict,
    }
    return render(request, 'resources/tasks3templete.html', context)

def registration(request):
    return render(request, 'resources/registrationform.html')

def table(request):
    return render(request, 'resources/table.html')
