from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Sample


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
