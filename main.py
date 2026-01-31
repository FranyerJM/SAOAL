import os
import sys
from src import CargadorDatos, Optimizador, AnalistaIA
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

# --- AGREGA ESTO PARA PROBAR ---
clave = os.getenv("GEMINI_API_KEY")
print(f"DEBUG: La clave leída es: '{clave}'")
# -------------------------------

# Configuración
ARCHIVO_DATOS = os.path.join("data", "data_demo.json")
API_KEY_GEMINI = os.getenv("GEMINI_API_KEY")

def main():
    print("===========================================================")
    print("   SAOAL - Sistema Automatizado de Optimización Logística")
    print("===========================================================\n")

    # 1. Inicialización de componentes
    try:
        cargador = CargadorDatos(ARCHIVO_DATOS)
        optimizador = Optimizador()
        # Si no tienes la API Key aún, comenta la línea de abajo y la parte del reporte
        analista = AnalistaIA(API_KEY_GEMINI) 
    except Exception as e:
        print(f"Error al inicializar componentes: {e}")
        return

    # 2. Carga de Datos
    try:
        datos_proyecto = cargador.cargar_datos()
        escenarios = datos_proyecto.get("escenarios", [])
        print(f"Escenarios encontrados: {len(escenarios)}\n")
    except Exception as e:
        print(f"Error cargando datos: {e}")
        return

    historial_resultados = []

    # 3. Procesamiento Iterativo (Bucle Principal)
    for escenario in escenarios:
        periodo = escenario.get("periodo")
        tipo = escenario.get("tipo_problema")
        datos = escenario.get("datos")

        print(f"--- Procesando: {periodo} ({tipo}) ---")
        
        try:
            # Validación específica del escenario
            cargador.validar_integridad_escenario(escenario)

            costo_optimo = 0
            detalle_asignacion = None

            # --- RESOLUCIÓN TRANSPORTE (VOGEL)  ---
            if tipo == "transporte":
                oferta = datos["oferta"]
                demanda = datos["demanda"]
                costos = datos["matriz_costos"]
                
                costo_optimo, matriz_res = optimizador.resolver_transporte_vogel(oferta, demanda, costos)
                detalle_asignacion = matriz_res
                print(f"Costo Mínimo (Vogel): ${costo_optimo}")

            # --- RESOLUCIÓN ASIGNACIÓN (HÚNGARO)  ---
            elif tipo == "asignacion":
                costos = datos["matriz_costos"]
                
                costo_optimo, lista_res = optimizador.resolver_asignacion_hungaro(costos)
                detalle_asignacion = lista_res
                print(f"Costo Mínimo (Húngaro): ${costo_optimo}")
                print(f"Asignaciones (Fila, Col, Costo): {lista_res}")

            else:
                print(f"Tipo de problema no reconocido: {tipo}")
                continue

            # Guardar resultado para la IA
            historial_resultados.append({
                "periodo": periodo,
                "tipo": tipo,
                "costo": costo_optimo,
                "asignacion": detalle_asignacion
            })

        except Exception as e:
            print(f"Error en el cálculo: {e}")

        print("") # Salto de línea

    # 4. Generación de Reporte con IA 
    print("===========================================================")
    print("Generando Reporte Ejecutivo con Cohere IA...")
    print("===========================================================")
    
    if historial_resultados:
        conclusion = analista.generar_reporte_ejecutivo(historial_resultados)
        
        print("\nREPORTE FINAL DEL ANALISTA IA:\n")
        print(conclusion)
        
        # Opcional: Guardar en archivo
        with open("reporte_final.txt", "w", encoding="utf-8") as f:
            f.write(conclusion)
        print("\nReporte guardado en 'reporte_final.txt'")
    else:
        print("No hay resultados suficientes para generar un reporte.")

if __name__ == "__main__":
    main()