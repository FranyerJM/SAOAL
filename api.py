import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Any
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# Importamos tus módulos existentes
from src import Optimizador, AnalistaIA

# Cargar variables de entorno
load_dotenv()

app = FastAPI(
    title="API SAOAL",
    description="Sistema Automatizado de Optimización y Análisis Logístico",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite conexiones desde cualquier origen (para desarrollo)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- MODELOS DE DATOS (Pydantic) ---
# Esto valida que el JSON que te envíen tenga la estructura correcta
class DatosMatematicos(BaseModel):
    origenes: Optional[List[str]] = []
    destinos: Optional[List[str]] = []
    matriz_costos: List[List[float]]
    oferta: Optional[List[float]] = []
    demanda: Optional[List[float]] = []

class Escenario(BaseModel):
    periodo: str
    tipo_problema: str  # "transporte" o "asignacion"
    datos: DatosMatematicos

class ProyectoInput(BaseModel):
    proyecto: str
    escenarios: List[Escenario]

# --- INICIALIZACIÓN DE COMPONENTES ---
try:
    api_key = os.getenv("GEMINI_API_KEY") # Recuerda que en tu .env usas este nombre aunque sea Cohere
    analista = AnalistaIA(api_key)
    optimizador = Optimizador()
except Exception as e:
    print(f"Error crítico iniciando servicios: {e}")

# --- ENDPOINTS ---

@app.get("/")
def home():
    return {"mensaje": "API SAOAL Operativa. Ve a /docs para probar el sistema."}

@app.post("/procesar-proyecto")
def procesar_proyecto(entrada: ProyectoInput):
    """
    Recibe un JSON completo con escenarios, resuelve Vogel/Húngaro 
    y retorna los cálculos + el reporte de la IA.
    """
    historial_resultados = []
    resultados_detalle = []

    for escenario in entrada.escenarios:
        tipo = escenario.tipo_problema.lower()
        periodo = escenario.periodo
        datos = escenario.datos
        
        costo_optimo = 0
        asignacion_res = None
        error = None

        try:
            # 1. Resolver Transporte (Vogel)
            if tipo == "transporte":
                if not datos.oferta or not datos.demanda:
                    raise ValueError("Se requieren oferta y demanda para transporte.")
                
                costo_optimo, asignacion_res = optimizador.resolver_transporte_vogel(
                    datos.oferta, 
                    datos.demanda, 
                    datos.matriz_costos
                )

            # 2. Resolver Asignación (Húngaro)
            elif tipo == "asignacion":
                costo_optimo, asignacion_res = optimizador.resolver_asignacion_hungaro(
                    datos.matriz_costos
                )
            
            else:
                error = f"Tipo de problema '{tipo}' no reconocido."

        except Exception as e:
            error = str(e)

        # Guardamos resultado para devolver al usuario
        res_struct = {
            "periodo": periodo,
            "tipo": tipo,
            "costo_optimo": costo_optimo,
            "asignacion": asignacion_res,
            "status": "error" if error else "success",
            "error_msg": error
        }
        resultados_detalle.append(res_struct)

        # Guardamos resultado simplificado para la IA (si no hubo error)
        if not error:
            historial_resultados.append({
                "periodo": periodo,
                "tipo": tipo,
                "costo": costo_optimo,
                "asignacion": asignacion_res
            })

    # 3. Generar Análisis con IA (Cohere)
    reporte_ia = "No se pudo generar el reporte (sin resultados válidos)."
    if historial_resultados:
        try:
            reporte_ia = analista.generar_reporte_ejecutivo(historial_resultados)
        except Exception as e:
            reporte_ia = f"Error conectando con IA: {str(e)}"

    return {
        "proyecto": entrada.proyecto,
        "resultados_matematicos": resultados_detalle,
        "analisis_ia": reporte_ia
    }