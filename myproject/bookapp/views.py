import os
from django.conf import settings
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from .models import Book
from .forms import BookForm


def book_list(request: HttpRequest) -> HttpResponse:
    books = Book.objects.all()
    return render(request, "bookapp/book_list.html", {"book_list": books})


def book_detail(request: HttpRequest, pk: int) -> HttpResponse:
    target = get_object_or_404(Book, pk=pk)
    return render(request, "bookapp/book_detail.html", {"book": target})


def book_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "書籍が正常に登録されました")
            return redirect("book_list")
    else:
        form = BookForm()
    return render(
        request, "bookapp/book_form.html", {"form": form, "title": "審査登録"}
    )


def book_update(request: HttpRequest, pk: int) -> HttpResponse:  # type: ignore
    target = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=target)
        if "cover-image-clear" in request.POST:
            cover_image_delete(target)
        if form.is_valid():
            form.save()
            messages.success(request, "書籍が正常に更新されました")
            return redirect("book_list")
    else:
        form = BookForm(instance=target)
        return render(
            request, "bookapp/book_form.html", {"form": form, "title": "書籍編集"}
        )


def book_delete(request: HttpRequest, pk: int) -> HttpResponse:
    target = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        cover_image_delete(target)
        target.delete()
        messages.success(request, "書籍が正常に削除されました")
        return redirect("book_list")
    return render(request, "bookapp/book_confirm_delete.html", {"book": target})


def add_message(request: HttpRequest) -> HttpResponse:
    messages.success(request, "これは成功メッセージです")
    messages.error(request, "これはエラーメッセージです")
    messages.info(request, "これは情報メッセージです")
    messages.warning(request, "これは警告メッセージです")
    messages.debug(request, "これはデバッグメッセージです")
    return redirect("display_messages")


def show_display(request: HttpRequest) -> HttpResponse:
    return render(request, "bookapp/show_all_messages.html")


def cover_image_delete(target: Book):
    if target.cover_image:
        image_path = os.path.join(settings.MEDIA_ROOT, target.cover_image.path)
        if os.path.exists(image_path):
            os.remove(image_path)
