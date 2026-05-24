from django.shortcuts import render
from .models import Redsocial


def rs(request):
    redes = Redsocial.objects.all()
    return render(request, "core/base.html", {"redes": redes})