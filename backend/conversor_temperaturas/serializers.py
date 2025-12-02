from decimal import Decimal
from rest_framework import serializers

class ConversionTemperaturaSerializer(serializers.Serializer):
    """
        Validaciones personalizadas a nivel de objeto
    """
    
    TEMP_MIN_C = Decimal("-273.15")
    TEMP_MIN_F = Decimal("-459.67")
    
    valor_temperatura = serializers.DecimalField(
        max_digits=7, 
        decimal_places=2,
        max_value=Decimal(100000),
        help_text="Valor de temperatura a convertir"
    )
    
    TIPO_CONVERSION_CHOICES = (
        ("C_F", "Celsius a Fahrenheit"),
        ("F_C", "Fahrenheit a Celsius"),
    )
    
    tipo_conversion = serializers.ChoiceField(
        choices=TIPO_CONVERSION_CHOICES,
        help_text='Dirección de la conversión: "C_F" o "F_C".'
    )
    
    def validate(self, data):
        
        valor_temperatura = data.get('valor_temperatura')
        tipo = data.get('tipo_conversion')
        
        if tipo == "C_F" and valor_temperatura < self.TEMP_MIN_C:
            raise serializers.ValidationError({
            "temperatura": f"Para convertir de Celsius a Fahrenheit, la temperatura no puede ser menor que {self.TEMP_MIN_C} °C (cero absoluto)."
        })
        
        if tipo == "F_C" and valor_temperatura < self.TEMP_MIN_F:
            raise serializers.ValidationError({
            "temperatura": f"Para convertir de Fahrenheit a Celsius, la temperatura no puede ser menor que {self.TEMP_MIN_F} °F (cero absoluto)."
        })
            
        return data