from django.db import models
from django.utils import timezone


class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Person(models.Model):

    name = models.CharField(max_length=100)

   

    def __str__(self):
        return self.name


class Task(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    assignee = models.ManyToManyField(
        Person,
        related_name='assigned_tasks',
        blank=True
    )

    STATUS_CHOICES = [
        ('ToDo', 'Todo'),
        ('in_progress', 'In progress'),
        ('done', 'Done'),
    ]

    PRIORITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]

    Taskname = models.CharField(max_length=200)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ToDo'
    )

    due_date = models.DateField(
        null=True,
        blank=True
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):

        if self.status == 'done':
            if self.completed_at is None:
                self.completed_at = timezone.now()
        else:
            self.completed_at = None

        super().save(*args, **kwargs)

    def __str__(self):
        return self.Taskname