from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Sample
from django.core.paginator import Paginator


def sample_list(request: HttpRequest) -> HttpResponse:
    samples = Sample.objects.all()
    return render(request, "appendixapp/list.html", {"samples": samples})


def sample_detail(request: HttpRequest, id: int) -> HttpResponse:
    sample = Sample.objects.get(id=id)
    return render(request, "appendixapp/detail.html", {"sample": sample})


def sample_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        name = request.POST.get("name")
        Sample.objects.create(name=name)
        return HttpResponse("作成成功！")
    return render(request, "appendixapp/create.html")


def sample_paginator(request: HttpRequest):
    samples = Sample.objects.all()
    paginator = Paginator(samples, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "appendixapp/sample_list.html", {"page_obj": page_obj})
