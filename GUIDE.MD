# 📘 SAOAL - Manual de Usuario y Guía de Operación

**Sistema Automatizado de Optimización y Análisis Logístico** _Desarrollado por Ing. Franyer Marin | Universidad José Antonio Páez_

---

## 🚀 Inicio Rápido

Antes de operar, asegúrate de tener el sistema corriendo:

1.  **Backend (API):** En tu terminal, ejecuta:
    ```bash
    uvicorn api:app --reload
    ```
2.  **Frontend (Interfaz):** Abre el archivo `index.html` en tu navegador web (Chrome, Edge, Firefox).

---

## 1️⃣ Modalidad 1: Modo Básico (Guiado)

> **Ideal para:** Gerentes, administradores o pruebas rápidas sin conocimientos de matrices matemáticas.

En este modo, el sistema te hace preguntas sencillas y construye la matriz matemática internamente.

### 📝 Ejemplo Paso a Paso (Problema de Transporte)

Imagina que tienes 2 Almacenes y debes enviar productos a 2 Tiendas minimizando costos.

1.  **Configuración General:**
    - **Nombre:** Distribución Enero
    - **Moneda:** Selecciona **$ (Dólares)** o **Bs (Bolívares)**.
    - **¿Qué quieres hacer?:** Selecciona **Mover Mercancía (Transporte)**.

2.  **Definir Orígenes (¿Desde dónde sale?):**
    - Nombre: `Almacén Norte` | Oferta: `100` -> Click en `+`
    - Nombre: `Almacén Sur` | Oferta: `50` -> Click en `+`

3.  **Definir Destinos (¿A dónde llega?):**
    - Nombre: `Tienda Centro` | Demanda: `80` -> Click en `+`
    - Nombre: `Tienda Este` | Demanda: `70` -> Click en `+`

4.  **Definir Costos (Tabla de Precios):**
    - Haz clic en **"Generar Tabla de Precios"**.
    - Llena las casillas que aparecen con el costo unitario de envío:
      - _Norte -> Centro:_ `5`
      - _Norte -> Este:_ `10`
      - _Sur -> Centro:_ `8`
      - _Sur -> Este:_ `4`

5.  **Ejecutar:**
    - Presiona el botón azul **EJECUTAR ANÁLISIS**.

---

## 2️⃣ Modalidad 2: Modo Ingeniero (Avanzado)

> **Ideal para:** Ingenieros de Operaciones, análisis académico y problemas complejos que requieren ajuste manual de matrices.

Aquí tienes control total sobre las dimensiones $N \times M$ de la matriz y puedes cargar múltiples escenarios simultáneos (ej: Mes 1, Mes 2, Mes 3).

### 📝 Ejemplo Paso a Paso (Problema de Asignación)

Supongamos que quieres asignar 3 Ingenieros a 3 Proyectos según sus tarifas.

1.  Haz clic en el botón **"Nuevo Escenario Matricial"**.
2.  **Configuración de la Tarjeta:**
    - **Periodo:** `Asignación Proyectos 2026`
    - **Tipo:** Selecciona **Asignación**.
    - **Filas:** `3` (Ingenieros).
    - **Columnas:** `3` (Proyectos).
    - Haz clic en **"Crear Matriz"**.

3.  **Llenado de la Matriz:**
    Introduce los costos (cuánto cobra cada ing. por cada proyecto):

    |                | Proy 1 (D1) | Proy 2 (D2) | Proy 3 (D3) |
    | :------------- | :---------: | :---------: | :---------: |
    | **Ing 1 (O1)** |     100     |     120     |     80      |
    | **Ing 2 (O2)** |     90      |     110     |     130     |
    | **Ing 3 (O3)** |     150     |     95      |     105     |

    _(Nota: En problemas de asignación pura, no necesitas llenar Oferta/Demanda extra, el sistema asume relación 1:1)._

4.  **Ejecutar:**
    - Presiona **EJECUTAR ANÁLISIS**.

---

## 3️⃣ Modalidad 3: JSON / Importar

> **Ideal para:** Carga masiva de datos, compartir ejercicios resueltos o integración con otros sistemas.

Puedes pegar el código JSON directamente o usar el botón **"Importar Archivo"**.

### 💾 Estructura de Datos (Para Copiar y Pegar)

Aquí tienes un JSON válido con dos escenarios listos para probar:

```json
{
  "proyecto": "Demo Importación SAOAL",
  "escenarios": [
    {
      "periodo": "Escenario A (Transporte)",
      "tipo_problema": "transporte",
      "datos": {
        "origenes": ["Planta A", "Planta B"],
        "destinos": ["Cliente 1", "Cliente 2", "Cliente 3"],
        "matriz_costos": [
          [10, 20, 5],
          [15, 10, 12]
        ],
        "oferta": [500, 700],
        "demanda": [400, 400, 400]
      }
    },
    {
      "periodo": "Escenario B (Asignación)",
      "tipo_problema": "asignacion",
      "datos": {
        "origenes": ["O1", "O2", "O3"],
        "destinos": ["D1", "D2", "D3"],
        "matriz_costos": [
          [15, 22, 30],
          [10, 18, 25],
          [12, 16, 20]
        ],
        "oferta": [],
        "demanda": []
      }
    }
  ]
}
```
