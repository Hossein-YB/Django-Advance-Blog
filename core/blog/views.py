from django.shortcuts import render


def indexview(request):
    context = {'name':"test"}
    return render(request, "base.html", context)