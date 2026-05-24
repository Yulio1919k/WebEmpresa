from .models import Redsocial


def redes_sociales(request):
    return {"redes": Redsocial.objects.all()}