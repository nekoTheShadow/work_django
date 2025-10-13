from django.forms import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin

from .forms import TodoForm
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


class TodoCreateView(SuccessMessageMixin, CreateView):
    model = models.Todo
    template_name = "todoapp/todo_create.html"
    success_url = reverse_lazy("todo_list")
    form_class = TodoForm
    success_message = "TODOが「登録」されました"


class TodoUpdateView(SuccessMessageMixin, UpdateView):
    model = models.Todo
    template_name = "todoapp/todo_update.html"
    success_url = reverse_lazy("todo_list")
    form_class = TodoForm
    success_message = "TODOが「更新」されました"

    def form_valid(self, form: BaseModelForm) -> HttpResponse:  # type: ignore[override]
        todo: models.Todo = form.save()
        print(f"タイトル：{todo.title} 更新日時：{todo.updated}")
        return super().form_valid(form)


class TodoDeleteView(SuccessMessageMixin, DeleteView):
    model = models.Todo
    template_name = "todoapp/todo_confirm_delete.html"
    success_url = reverse_lazy("todo_list")
    success_message = "TODOが「削除」されました"
