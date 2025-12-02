<script setup>
import { ref } from 'vue'

// Variables reactivas para cada input
const valorTemperatura = ref(null)
const tipoConversion = ref("C_F") //Se muestra por defecto Celsius a Fahrnheit

// Opciones disponibles para el desplegable
const opcionesTipoConversion = [
  { value: 'C_F', label: '°C → °F' },
  { value: 'F_C', label: '°F → °C' },
]

const etiquetasConversion = {
  C_F: 'Celsius → Fahrenheit',
  F_C: 'Fahrenheit → Celsius'
}

const unidadSalida = {
  C_F: '°F', // si convierto de Celsius a Fahrenheit, termino en °F
  F_C: '°C', // si convierto de Fahrenheit a Celsius, termino en °C
}

// Estados generales de la UI
const loading = ref(false)
const resultado = ref(null)
const errores = ref(null)

// Funcion que llama a la API
async function convertirTemperatura() {
  
  loading.value = true
  resultado.value = null
  errores.value = null

  // Armado del objeto a enviar al backend
  const payload = {
    valor_temperatura: Number(valorTemperatura.value),
    tipo_conversion: tipoConversion.value
  }

  try {
    const response = await fetch('http://127.0.0.1:8000/api/v1/convertir-temperatura/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    })

    if (response.ok) {
      const data = await response.json()
      resultado.value = data
    } else {
      const errorData = await response.json()
      errores.value = errorData
    }
  } catch (error) {
    errores.value = { detalle: ['Error de conexión con el servidor.'] }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <!-- Parte visual: HTML con “superpoderes” de Vue -->
  <div class="app-container">
    <h1>Conversion de temperatura C° - F°</h1>
    <p class="descripcion">
      Esta mini herramienta usa la API en Django REST Framework para convertir
      temperaturas de Celsius a Fahrenheit y viceversa.
    </p>

    <div class="panel">

      <div class="campo">
        <label>Valor a convertir:</label>
        <input type="number" min="0" v-model="valorTemperatura" class="input-numero" />
      </div>

      <div class="campo">
        <label>Tipo de conversion:</label>
        <select v-model="tipoConversion">
          <option v-for="opcion in opcionesTipoConversion" :key="opcion.value" :value="opcion.value">
            {{ opcion.label }}
          </option>
        </select>
      </div>

      <button class="btn-convertir" @click="convertirTemperatura" :disabled="loading">
        {{ loading ? 'Convirtiendo...' : 'Convertir' }}
      </button>

      <div v-if="resultado" class="resultado">
      <!-- Resultado recibido desde el view -->
        <h3 class="resultado-dato">
          Temperatura: {{ resultado.resultado.toFixed(2) }} 
          {{ unidadSalida[resultado.detalle.tipo_conversion] }}
        </h3>
        <h3 class="resultado-dato">
          Conversion: {{ etiquetasConversion[resultado.detalle.tipo_conversion] }}
        </h3>
      </div>

      <div v-if="errores" class="errores">
        <h2>Errores</h2>

        <ul class="lista-errores">
          <li v-for="(mensajes, campo) in errores" :key="campo">
            <strong v-if="campo !== 'non_field_errors' && campo !== 'detalle'">
              {{ campo }}:
            </strong>
            <strong v-else>
              General:
            </strong>

            <span v-if="Array.isArray(mensajes)">
              {{ mensajes.join(' ') }}
            </span>
            <span v-else>
              {{ mensajes }}
            </span>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<style scoped></style>
