Markdown

# SAOAL - Sistema Automatizado de Optimización y Análisis Logístico

> **Proyecto de Programación Matemática**
> Optimización de transporte y asignación con análisis inteligente mediante IA Generativa.

---

## 🎓 Información Académica

| Campo           | Detalle                           |
| :-------------- | :-------------------------------- |
| **Universidad** | **Universidad José Antonio Páez** |
| **Facultad**    | Facultad de Ingeniería            |
| **Escuela**     | Escuela de Computación            |
| **Materia**     | Programación Matemática           |
| **Profesor**    | Ing. Argenis                      |
| **Autor**       | **Franyer Marin**                 |
| **C.I.**        | **32.293.396**                    |

---

## 📋 Descripción del Proyecto

**SAOAL** es una herramienta desarrollada en Python diseñada para resolver problemas complejos de Investigación de Operaciones de manera iterativa a través del tiempo.

[cite_start]El sistema procesa múltiples escenarios logísticos definidos en un archivo JSON, aplica algoritmos heurísticos y exactos para encontrar soluciones óptimas, y finalmente utiliza la API de **Google Gemini** para actuar como un consultor experto, analizando tendencias y generando un reporte ejecutivo automático sobre la eficiencia de las operaciones[cite: 1498, 1499, 1500].

### 🚀 Características Principales

1.  [cite_start]**Motor de Transporte (Vogel):** Implementación del Método de Aproximación de Vogel (VAM) para minimizar costos de distribución logística[cite: 1504].
2.  [cite_start]**Motor de Asignación (Húngaro):** Implementación del Algoritmo Húngaro para la asignación óptima de tareas a recursos ($n \times n$)[cite: 1505].
3.  [cite_start]**Análisis con IA (Gemini):** Integración con Google Generative AI para interpretar los resultados matemáticos, detectar anomalías en los costos y sugerir mejoras estratégicas[cite: 1507, 1508].
4.  [cite_start]**Procesamiento por Lotes:** Capacidad para resolver múltiples periodos (mes a mes) en una sola ejecución para análisis de tendencias[cite: 1502].

---

## 📂 Estructura del Proyecto

```text
SAOAL_Project/
│
├── data/
│   └── data_demo.json       # Archivo de entrada con escenarios y matrices
│
├── src/                     # Código fuente modular (POO)
│   ├── __init__.py
│   ├── cargador_datos.py    # Gestión y validación de JSON
│   ├── optimizador.py       # Algoritmos Vogel y Húngaro
│   └── integracion_ia.py    # Conexión con Gemini API
│
├── main.py                  # Script principal de ejecución
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Documentación
```

## 🛠️ Requisitos e Instalación

### Prerrequisitos

- Python 3.8+ instalado en el sistema.
- Una API Key de Google Gemini (Google AI Studio).

### Instalación de Dependencias

Ejecuta el siguiente comando en tu terminal para instalar las librerías necesarias (Munkres para el algoritmo Húngaro y el SDK de Google):

```bash
pip install munkres google-generativeai
```

## ⚙️ Configuración y Uso

### 1. Configurar la API Key

Abre el archivo `main.py` y busca la variable de configuración para pegar tu clave de API:

```python
# main.py
API_KEY_GEMINI = "PEGA_TU_API_KEY_AQUI"
```

### 2. Preparar los Datos

Edita el archivo `data/data_demo.json` con tus escenarios. El formato debe ser:

```json
{
  "escenarios": [
    {
      "periodo": "Mes 1",
      "tipo_problema": "transporte",
      "datos": {
        "origenes": ["A", "B"],
        "destinos": ["1", "2", "3"],
        "matriz_costos": [
          [10, 15, 20],
          [12, 18, 14]
        ],
        "oferta": [500, 700],
        "demanda": [400, 400, 400]
      }
    }
  ]
}
```

### 3. Ejecutar el Sistema

Desde la consola, corre el script principal:

```bash
python main.py
```

### 4. Resultados

El programa mostrará en consola:

- El costo mínimo calculado para cada periodo.
- La matriz de asignación óptima.
- Reporte final: Una conclusión redactada por la Inteligencia Artificial analizando tus resultados.

## ⚖️ Metodología

El proyecto sigue el paradigma de Programación Orientada a Objetos (POO) para garantizar modularidad y escalabilidad.

- **Clase CargadorDatos**: Manejo de I/O y validaciones de integridad.
- **Clase Optimizador**: Lógica matemática pura.
- **Clase AnalistaIA**: Interfaz con el LLM (Large Language Model).
