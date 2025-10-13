from typing import Any
from django.forms import BaseModelForm
from django.http import HttpRequest, HttpResponse
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .forms import TodoForm
from . import models
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


import io
import base64
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from django.shortcuts import render
from django.views import View


class TodoListView(LoginRequiredMixin, ListView):
    model = models.Todo
    paginate_by = 2
    template_name = "todoapp/todo_list.html"
    context_object_name = "todos"


class TodoDetailView(LoginRequiredMixin, DetailView):
    model = models.Todo
    template_name = "todoapp/todo_detail.html"
    context_object_name = "todo"


class TodoCreateView(
    SuccessMessageMixin, LoginRequiredMixin, PermissionRequiredMixin, CreateView
):
    model = models.Todo
    template_name = "todoapp/todo_create.html"
    success_url = reverse_lazy("todo_list")
    form_class = TodoForm
    success_message = "TODOが「登録」されました"
    permission_required = "todoapp.add_todo"


class TodoUpdateView(
    SuccessMessageMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView
):
    model = models.Todo
    template_name = "todoapp/todo_update.html"
    success_url = reverse_lazy("todo_list")
    form_class = TodoForm
    success_message = "TODOが「更新」されました"
    permission_required = "todoapp.change_todo"

    def form_valid(self, form: BaseModelForm) -> HttpResponse:  # type: ignore[override]
        todo: models.Todo = form.save()
        print(f"タイトル：{todo.title} 更新日時：{todo.updated}")
        return super().form_valid(form)


class TodoDeleteView(
    SuccessMessageMixin, LoginRequiredMixin, PermissionRequiredMixin, DeleteView
):
    model = models.Todo
    template_name = "todoapp/todo_confirm_delete.html"
    success_url = reverse_lazy("todo_list")
    success_message = "TODOが「削除」されました"
    permission_required = "todoapp.delete_todo"


class TodoAnalyticsView(View, LoginRequiredMixin):
    template_name = "todoapp/todo_analytics.html"

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))  # type: ignore

        stats = models.Todo.get_completion_status()
        labels = ["Completed", "Incompleted"]
        sizes = [stats["completed"], stats["not_completed"]]
        colors = ["#66FF99", "#FF3399"]
        ax1.pie(sizes, labels=labels, colors=colors, autopct="%1.1f%%", startangle=90)
        ax1.axis("equal")
        ax1.set_title("Task Completion Rate")

        df = models.Todo.get_todos_dataframe()
        if not df.empty:
            df["created_date"] = df["created"].dt.date
            daily_counts = df.groupby("created_date").size()  # type: ignore
            recently_counts = daily_counts.tail(7)
            ax2.set_ylim(0, 5)
            recently_counts.plot(kind="bar", ax=ax2, color="#4e73df")
            plt.xticks(rotation=20)  # type: ignore
            ax2.set_title("Recent Task Creation")
            ax2.set_ylabel("Number of Task")
            ax2.set_xlabel("Creation Date")

        buffer = io.BytesIO()
        plt.tight_layout()
        plt.savefig(buffer, format="png")  # type: ignore
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()

        graph = base64.b64encode(image_png).decode("utf-8")
        context: dict[str, Any] = {
            "stats": stats,
            "graph": graph,
        }
        return render(request, self.template_name, context)
