import json
import os

class CargadorDatos:
    """
    Clase responsable de la lectura y validación de los archivos de entrada (JSON).
    """

    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo

    def cargar_datos(self):
        """
        Lee el archivo JSON y valida su estructura básica.
        Retorna: Diccionario con los datos o lanza una excepción.
        """
        if not os.path.exists(self.ruta_archivo):
            raise FileNotFoundError(f"El archivo {self.ruta_archivo} no existe.")

        try:
            with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            # Validación básica de claves necesarias
            if "escenarios" not in datos:
                raise ValueError("El archivo JSON no contiene la clave 'escenarios'.")
            
            print(f"Datos cargados correctamente: {datos['proyecto']}")
            return datos

        except json.JSONDecodeError:
            raise ValueError("Error al decodificar el archivo JSON. Verifica el formato.")
        except Exception as e:
            raise Exception(f"Error inesperado al cargar datos: {e}")

    def validar_integridad_escenario(self, escenario):
        """
        Valida que un escenario específico tenga oferta, demanda y costos coherentes.
        """
        datos = escenario['datos']
        # Validar que no haya números negativos
        if any(o < 0 for o in datos.get('oferta', [])) or any(d < 0 for d in datos.get('demanda', [])):
            raise ValueError(f"Error en {escenario['periodo']}: No se permiten ofertas o demandas negativas.")
        
        # Validar dimensiones de la matriz
        filas = len(datos['matriz_costos'])
        columnas = len(datos['matriz_costos'][0])
        if filas != len(datos['origenes']) or columnas != len(datos['destinos']):
            raise ValueError(f"Error en {escenario['periodo']}: Las dimensiones de la matriz no coinciden con orígenes/destinos.")
        
        return True