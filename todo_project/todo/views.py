from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator


from .models import Task, Category, Person
from .forms import TaskForm

# from django.db.models import Count
# from django.db.models import Count, Max, Min, Avg

# Dashboard
def dashboard(request):

    context = {
        'total_tasks': Task.objects.count(),
        'pending_tasks': Task.objects.filter(status='ToDo').count(),
        'in_progress_tasks': Task.objects.filter(status='in_progress').count(),
        'completed_tasks': Task.objects.filter(status='done').count(),
        'recent_tasks': Task.objects.order_by('-created_at')[:5],
    }

    return render(request, 'dashboard.html', context)



# Task List
def task_list(request):

    tasks = Task.objects.select_related(
        'category'
    ).prefetch_related(
        'assignee'
    ).order_by('id')#.distinct()
    
   
 
    query = request.GET.get('search', '')
    selected_status = request.GET.get('status', '')
    selected_priority = request.GET.get('priority', '')
    selected_category = request.GET.get('category', '')
    selected_assignee = request.GET.get('assignee', '')

    if query:
        tasks = tasks.filter(Taskname__icontains=query)

    if selected_status:
        tasks = tasks.filter(status=selected_status)

    if selected_priority:
        tasks = tasks.filter(priority=selected_priority)

    if selected_category.isdigit():
        tasks = tasks.filter(category_id=selected_category)
        

    if selected_assignee.isdigit():
        tasks = tasks.filter(assignee__id=selected_assignee)

    persons = Person.objects.all()
    categories = Category.objects.all()
   

    params = request.GET.copy()
    params.pop('page', None)
    filter_params = params.urlencode()
#     result = tasks.aggregate(total_tasks=Count('id'))
    
#     print(result)
#     if selected_assignee.isdigit():
#      tasks = tasks.filter(
#         assignee__id=selected_assignee
#     )

#     summary = tasks.aggregate(
#     total_tasks=Count('id'),
#     max_id=Max('id'),
#     min_id=Min('id'),
#     avg_id=Avg('id')
# )


    paginator = Paginator(tasks, 5)
    page_obj = paginator.get_page(
        request.GET.get('page')
    )

    context = {
        'tasks': page_obj,
        # 'total_tasks': result['total_tasks'],
        # 'summary': summary,
        'persons': persons,
        'categories': categories,
        'selected_assignee': selected_assignee,
        'selected_status': selected_status,
        'selected_priority': selected_priority,
        'selected_category': selected_category,
        'query': query,
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
        'filter_params': filter_params,
    }

    return render(request, 'list.html', context)

# Create Task


def task_create(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save()

            # New person
            new_person_name = request.POST.get(
                'new_person', ''
            ).strip()

            if new_person_name:

                person, created = Person.objects.get_or_create(
                    name__iexact=new_person_name,
                    defaults={'name': new_person_name}
                )

                task.assignee.add(person)

            messages.success(request, 'Task created successfully!')

            return redirect('task_list')

    else:
        form = TaskForm()

    return render(
        request,
        'create.html',
        {'form': form}
    )


# Update Task

def task_update(request, id):

    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            task = form.save()

            new_person_name = request.POST.get(
                'new_person', ''
            ).strip()

            if new_person_name:

                person, created = Person.objects.get_or_create(
                    name__iexact=new_person_name,
                    defaults={'name': new_person_name}
                )

                task.assignee.add(person)

            messages.success(request, 'Task updated successfully!')

            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(
        request,
        'update.html',
        {'form': form, 'task': task}
    )


# def task_update(request, id):

#     task = get_object_or_404(Task, id=id)

#     if request.method == 'POST':
#         form = TaskForm(request.POST, instance=task)

#         if form.is_valid():
#             updated_task = form.save()
#             messages.success(request, f"'{updated_task.Taskname}' updated successfully!")
#             return redirect('task_list')
#     else:
#         form = TaskForm(instance=task)

#     return render(request, 'update.html', {'form': form, 'task': task})


# Delete Task
def task_delete(request, id):

    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')

    return redirect('task_list')


# Delete Page
def task_delete_list(request):

    tasks = Task.objects.all().order_by('id')

    return render(request, 'delete.html', {'tasks': tasks})


# Delete Selected Tasks
def task_bulk_delete(request):

    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected_tasks')

        if selected_ids:
            deleted_count, _ = Task.objects.filter(id__in=selected_ids).delete()
            messages.success(request, f"{deleted_count} task(s) deleted successfully!")
        else:
            messages.warning(request, 'Please select at least one task.')

    return redirect('task_delete_list')
    