from django.http import HttpRequest, HttpResponse


def show_hello(request: HttpRequest):
    return HttpResponse("ハロー、Django")
