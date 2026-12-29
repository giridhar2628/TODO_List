from django.contrib import admin
from .models import Category, Person, Task


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        
    )

 

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'Taskname',
        'status',
        'get_assignees',
        'due_date',
        'priority',
        'category',
        'created_at',
    )

    list_filter = (
        'status',
        'priority',
        'category',
        'assignee',
    )

    search_fields = (
        'Taskname',
        'assignee__name',
        'assignee__email',
    )

    @admin.display(description='Assignees')
    def get_assignees(self, obj):

        return ", ".join(
            person.name for person in obj.assignee.all()
        ) or "No Assignee"
