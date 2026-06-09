from django.http import JsonResponse
from .models import Produto

# Create your views here.
#from .serializers import ProdutoSerializer

def listar_produtos(request):
    produtos = Produto.objects.all().values()
    return JsonResponse(list(produtos),safe=False)