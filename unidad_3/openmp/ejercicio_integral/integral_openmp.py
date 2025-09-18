#!/usr/bin/env python3
"""
Ejemplo de OpenMP en Python para resolver una integral usando la regla del trapecio.
Calcula la integral de f(x) = x^2 + 2x + 1 en el intervalo [0, 10]
"""

import numpy as np
import time
from numba import jit, prange
import multiprocessing as mp

@jit(nopython=True)
def funcion_a_integrar(x):
    """
    Función a integrar: f(x) = x^2 + 2x + 1
    """
    return x**2 + 2*x + 1

@jit(nopython=True, parallel=True)
def integral_trapecio_paralela(a, b, n):
    """
    Calcula la integral usando la regla del trapecio con paralelización OpenMP
    usando Numba.
    
    Args:
        a: límite inferior de integración
        b: límite superior de integración  
        n: número de trapecios (más trapecios = mayor precisión)
    
    Returns:
        float: valor aproximado de la integral
    """
    h = (b - a) / n
    suma = 0.0
    
    # Paralelización con prange (equivalente a OpenMP parallel for)
    for i in prange(n + 1):
        x = a + i * h
        if i == 0 or i == n:
            suma += funcion_a_integrar(x) / 2.0
        else:
            suma += funcion_a_integrar(x)
    
    return suma * h

def integral_trapecio_secuencial(a, b, n):
    """
    Versión secuencial para comparar rendimiento.
    """
    h = (b - a) / n
    suma = 0.0
    
    for i in range(n + 1):
        x = a + i * h
        if i == 0 or i == n:
            suma += funcion_a_integrar(x) / 2.0
        else:
            suma += funcion_a_integrar(x)
    
    return suma * h

def main():
    """
    Función principal que ejecuta el cálculo de la integral
    """
    print("=== Cálculo de Integral con OpenMP en Python ===")
    print("Función: f(x) = x^2 + 2x + 1")
    print("Intervalo: [0, 10]")
    print("Método: Regla del trapecio")
    print()
    
    # Parámetros de integración
    a = 0.0  # límite inferior
    b = 10.0  # límite superior
    n = 1000000  # número de trapecios
    
    print(f"Número de trapecios: {n:,}")
    print(f"Número de hilos disponibles: {mp.cpu_count()}")
    print()
    
    # Cálculo secuencial
    print("Ejecutando versión secuencial...")
    inicio_secuencial = time.time()
    resultado_secuencial = integral_trapecio_secuencial(a, b, n)
    tiempo_secuencial = time.time() - inicio_secuencial
    
    print(f"Resultado secuencial: {resultado_secuencial:.10f}")
    print(f"Tiempo secuencial: {tiempo_secuencial:.6f} segundos")
    print()
    
    # Cálculo paralelo (primera ejecución para compilación JIT)
    print("Ejecutando versión paralela (primera vez - compilación JIT)...")
    inicio_paralelo_1 = time.time()
    resultado_paralelo_1 = integral_trapecio_paralela(a, b, n)
    tiempo_paralelo_1 = time.time() - inicio_paralelo_1
    
    print(f"Resultado paralelo (1ra ejecución): {resultado_paralelo_1:.10f}")
    print(f"Tiempo paralelo (1ra ejecución): {tiempo_paralelo_1:.6f} segundos")
    print()
    
    # Cálculo paralelo (segunda ejecución - ya compilado)
    print("Ejecutando versión paralela (segunda vez - ya compilado)...")
    inicio_paralelo_2 = time.time()
    resultado_paralelo_2 = integral_trapecio_paralela(a, b, n)
    tiempo_paralelo_2 = time.time() - inicio_paralelo_2
    
    print(f"Resultado paralelo (2da ejecución): {resultado_paralelo_2:.10f}")
    print(f"Tiempo paralelo (2da ejecución): {tiempo_paralelo_2:.6f} segundos")
    print()
    
    # Análisis de resultados
    print("=== Análisis de Resultados ===")
    print(f"Diferencia entre secuencial y paralelo: {abs(resultado_secuencial - resultado_paralelo_2):.2e}")
    
    if tiempo_secuencial > 0 and tiempo_paralelo_2 > 0:
        speedup = tiempo_secuencial / tiempo_paralelo_2
        print(f"Speedup: {speedup:.2f}x")
        print(f"Eficiencia: {(speedup / mp.cpu_count()) * 100:.1f}%")
    
    # Valor teórico de la integral
    # ∫(x^2 + 2x + 1)dx = [x^3/3 + x^2 + x] de 0 a 10
    valor_teorico = (b**3/3 + b**2 + b) - (a**3/3 + a**2 + a)
    print(f"Valor teórico: {valor_teorico:.10f}")
    print(f"Error absoluto: {abs(resultado_paralelo_2 - valor_teorico):.2e}")
    print(f"Error relativo: {abs(resultado_paralelo_2 - valor_teorico) / valor_teorico * 100:.6f}%")

if __name__ == "__main__":
    main()
