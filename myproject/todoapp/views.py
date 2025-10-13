from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from . import models
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


class TodoListView(ListView):
    model = models.Todo
    template_name = "todoapp/todo_list.html"
    context_object_name = "todos"


class TodoDetailView(DetailView):
    model = models.Todo
    template_name = "todoapp/todo_detail.html"
    context_object_name = "todo"


class TodoCreateView(CreateView):
    model = models.Todo
    template_name = "todoapp/todo_create.html"
    fields = ["title", "memo", "completed"]
    success_url = reverse_lazy("todo_list")


class TodoUpdateView(UpdateView):
    model = models.Todo
    template_name = "todoapp/todo_update.html"
    fields = ["title", "memo", "completed"]
    success_url = reverse_lazy("todo_list")

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        todo: models.Todo = form.save()
        print(f"タイトル：{todo.title} 更新日時：{todo.updated}")
        return super().form_valid(form)


class TodoDeleteView(DeleteView):
    model = models.Todo
    template_name = "todoapp/todo_confirm_delete.html"
    success_url = reverse_lazy("todo_list")
