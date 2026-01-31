import copy
import sys
# Intentamos importar munkres, si no está, avisamos
try:
    from munkres import Munkres
except ImportError:
    print("Error: La librería 'munkres' no está instalada. Ejecuta: pip install munkres")
    sys.exit(1)

class Optimizador:
    """
    Motor de cálculo que contiene los algoritmos de resolución (Vogel y Húngaro).
    """

    def resolver_transporte_vogel(self, oferta, demanda, costos):
        """
        Implementación del Método de Aproximación de Vogel (VAM).
        Retorna: (costo_total, matriz_asignacion)
        """
        # Hacemos copias para no modificar los originales
        S = oferta.copy()
        D = demanda.copy()
        C = copy.deepcopy(costos)
        
        n_filas = len(S)
        n_cols = len(D)
        asignacion = [[0 for _ in range(n_cols)] for _ in range(n_filas)]
        costo_total = 0
        
        # Balanceo de oferta y demanda (si es necesario agregar ficticio)
        suma_oferta = sum(S)
        suma_demanda = sum(D)
        
        if suma_oferta != suma_demanda:
            # Nota: Para este ejemplo simplificado asumimos balanceo o reportamos.
            # En un sistema real completo se añade fila/columna dummy aquí.
            print(f"Advertencia: Problema no balanceado (Oferta {suma_oferta} != Demanda {suma_demanda}). Se procederá igual.")

        # Lógica iterativa de Vogel
        # Mientras haya oferta y demanda disponible
        while sum(S) > 0 and sum(D) > 0:
            row_penalties = []
            col_penalties = []
            
            # Calcular penalizaciones fila
            for i in range(n_filas):
                if S[i] == 0:
                    row_penalties.append(-1)
                    continue
                valid_costs = [C[i][j] for j in range(n_cols) if D[j] > 0]
                if len(valid_costs) >= 2:
                    sorted_c = sorted(valid_costs)
                    row_penalties.append(sorted_c[1] - sorted_c[0])
                elif len(valid_costs) == 1:
                    row_penalties.append(valid_costs[0]) # Prioridad alta si solo queda uno
                else:
                    row_penalties.append(-1)

            # Calcular penalizaciones columna
            for j in range(n_cols):
                if D[j] == 0:
                    col_penalties.append(-1)
                    continue
                valid_costs = [C[i][j] for i in range(n_filas) if S[i] > 0]
                if len(valid_costs) >= 2:
                    sorted_c = sorted(valid_costs)
                    col_penalties.append(sorted_c[1] - sorted_c[0])
                elif len(valid_costs) == 1:
                    col_penalties.append(valid_costs[0])
                else:
                    col_penalties.append(-1)

            # Encontrar la mayor penalización
            max_row_p = max(row_penalties)
            max_col_p = max(col_penalties)

            r, c = -1, -1

            if max_row_p >= max_col_p:
                r = row_penalties.index(max_row_p)
                # Buscar menor costo en fila r
                min_c = float('inf')
                for j in range(n_cols):
                    if D[j] > 0 and C[r][j] < min_c:
                        min_c = C[r][j]
                        c = j
            else:
                c = col_penalties.index(max_col_p)
                # Buscar menor costo en columna c
                min_r = float('inf')
                for i in range(n_filas):
                    if S[i] > 0 and C[i][c] < min_r:
                        min_r = C[i][c]
                        r = i
            
            # Asignar cantidad
            cantidad = min(S[r], D[c])
            asignacion[r][c] = cantidad
            costo_total += cantidad * costos[r][c]
            
            S[r] -= cantidad
            D[c] -= cantidad

        return costo_total, asignacion

    def resolver_asignacion_hungaro(self, matriz_costos):
        """
        Implementación del Algoritmo Húngaro usando la librería Munkres.
        Basado en la tarea 'uso_munkres.py'.
        """
        m = Munkres()
        # Munkres modifica la matriz, así que pasamos una copia si queremos preservar la original
        # o usamos compute directamente.
        
        # Validar si es cuadrada (paso teórico importante)
        filas = len(matriz_costos)
        cols = len(matriz_costos[0])
        
        if filas != cols:
            # Aquí iría lógica de balanceo (agregar dummy con ceros)
            print("Matriz no cuadrada. El algoritmo Húngaro requiere matriz n x n. Se recomienda balancear.")
        
        indexes = m.compute(copy.deepcopy(matriz_costos))
        
        asignacion_optima = []
        costo_total = 0
        
        for row, col in indexes:
            valor = matriz_costos[row][col]
            costo_total += valor
            asignacion_optima.append((row, col, valor))
            
        return costo_total, asignacion_optima