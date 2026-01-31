import cohere
import os

class AnalistaIA:
    """
    Clase encargada de enviar los resultados matemáticos a la API de Cohere
    para obtener conclusiones estratégicas.
    """

    def __init__(self, api_key):
        if not api_key:
            raise ValueError("API Key de Cohere no proporcionada.")
        
        # Inicialización del cliente de Cohere
        self.client = cohere.Client(api_key)
        
        # CORRECCIÓN: Usamos el modelo que sí tienes activo en tu cuenta
        self.model_name = "command-a-03-2025" 

    def generar_reporte_ejecutivo(self, historial_resultados):
        """
        Genera un prompt con los datos históricos y solicita análisis a Cohere.
        """
        
        # 1. Construcción del Prompt
        prompt_text = """
        Actúa como un Consultor Senior en Logística y Cadena de Suministro.
        Analiza los siguientes resultados obtenidos de un sistema de optimización (Transporte y Asignación)
        a lo largo de varios periodos.

        DATOS DEL PROYECTO:
        """
        
        for res in historial_resultados:
            prompt_text += f"\n- Periodo: {res['periodo']}"
            prompt_text += f"\n  Tipo: {res['tipo']}"
            prompt_text += f"\n  Costo Total Óptimo: ${res['costo']}"
            prompt_text += f"\n  Detalles: {str(res['asignacion'])}"
            prompt_text += "\n-----------------------------------"

        prompt_text += """
        
        SOLICITUD:
        1. Identifica la tendencia de los costos (¿suben o bajan?).
        2. Detecta si hubo algún periodo con costos inusualmente altos.
        3. Redacta una conclusión ejecutiva de 1 párrafo recomendando acciones.
        """

        try:
            print(f"Enviando datos a Cohere ({self.model_name}) para análisis...")
            
            # Sintaxis de Cohere
            response = self.client.chat(
                model=self.model_name,
                message=prompt_text,
                temperature=0.3
            )
            
            return response.text
            
        except Exception as e:
            return f"Error al conectar con Cohere: {str(e)}"