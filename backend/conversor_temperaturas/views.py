from decimal import Decimal
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import ConversionTemperaturaSerializer
# Create your views here.

class ConversionTemperatura(APIView):
    """
    Convierte las temperaturas de C° a F° y viceversa.
    """
    FACTOR_C_F = Decimal("9") / Decimal("5")
    FACTOR_F_C = Decimal("5") / Decimal("9")
    OFFSET = Decimal("32")
    
    def post(self, request):
        serializer = ConversionTemperaturaSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        valor_temperatura = serializer.validated_data['valor_temperatura']
        tipo_conversion = serializer.validated_data['tipo_conversion']

        if tipo_conversion == "C_F":
            valor_convertido = (valor_temperatura * self.FACTOR_C_F) + self.OFFSET
        elif tipo_conversion == "F_C":
            valor_convertido = (valor_temperatura - self.OFFSET) * self.FACTOR_F_C
        else:
            return Response(
                {"detalle": "Tipo de conversión no soportado."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            
        return Response(
            {
                "resultado": valor_convertido,
                "detalle": {
                    "valor_a_convertir": valor_temperatura,
                    "tipo_conversion": tipo_conversion,
                }
            },
            status=status.HTTP_200_OK
        )