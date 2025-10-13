import typing
from django.db import models
from django_pandas.io import read_frame  # type: ignore


class Todo(models.Model):
    title = models.CharField(max_length=30)
    memo = models.TextField(null=True, blank=True)
    completed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.title

    class Meta:
        ordering = ["-created"]

    @classmethod
    def get_completion_status(cls: typing.Type["Todo"]) -> dict[str, int | float]:
        todos = cls.objects.all()
        completed = todos.filter(completed=True).count()
        not_completed = todos.filter(completed=False).count()
        total = completed + not_completed
        if total > 0:
            completion_rate = round(completed / total * 100, 2)
        else:
            completion_rate = 0
        return {
            "completed": completed,
            "not_completed": not_completed,
            "total": total,
            "completion_rate": completion_rate,
        }

    @classmethod
    def get_todos_dataframe(cls: typing.Type["Todo"]):
        todos = cls.objects.all()
        return read_frame(todos)
