#!/usr/bin/env python3
"""
Ejemplo de MPI en Python para resolver una integral usando la regla del trapecio.
Calcula la integral de f(x) = x^2 + 2x + 1 en el intervalo [0, 10]
"""

import numpy as np
import time
from mpi4py import MPI

def funcion_a_integrar(x):
    """
    Función a integrar: f(x) = x^2 + 2x + 1
    """
    return x**2 + 2*x + 1

def integral_trapecio_local(a, b, n_local):
    """
    Calcula la integral usando la regla del trapecio para un subintervalo local.
    
    Args:
        a: límite inferior del subintervalo local
        b: límite superior del subintervalo local
        n_local: número de trapecios para este subintervalo
    
    Returns:
        float: valor aproximado de la integral para este subintervalo
    """
    if n_local <= 0:
        return 0.0
    
    h = (b - a) / n_local
    suma = 0.0
    
    for i in range(n_local + 1):
        x = a + i * h
        if i == 0 or i == n_local:
            suma += funcion_a_integrar(x) / 2.0
        else:
            suma += funcion_a_integrar(x)
    
    return suma * h

def main():
    """
    Función principal que ejecuta el cálculo de la integral usando MPI
    """
    # Inicializar MPI
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    
    # Solo el proceso 0 imprime información general
    if rank == 0:
        print("=== Cálculo de Integral con MPI en Python ===")
        print("Función: f(x) = x^2 + 2x + 1")
        print("Intervalo: [0, 10]")
        print("Método: Regla del trapecio distribuida")
        print()
        print(f"Número de procesos MPI: {size}")
    
    # Parámetros de integración
    a_global = 0.0  # límite inferior global
    b_global = 10.0  # límite superior global
    n_global = 1000000  # número total de trapecios
    
    if rank == 0:
        print(f"Número total de trapecios: {n_global:,}")
        print()
    
    # Sincronizar todos los procesos
    comm.Barrier()
    
    # Iniciar medición de tiempo
    inicio_tiempo = time.time()
    
    # Dividir el trabajo entre procesos
    # Cada proceso calcula una parte del intervalo
    intervalo_por_proceso = (b_global - a_global) / size
    a_local = a_global + rank * intervalo_por_proceso
    b_local = a_global + (rank + 1) * intervalo_por_proceso
    
    # Dividir el número de trapecios entre procesos
    n_local = n_global // size
    if rank < n_global % size:
        n_local += 1
    
    # Cada proceso calcula su parte de la integral
    resultado_local = integral_trapecio_local(a_local, b_local, n_local)
    
    # Imprimir información de cada proceso
    print(f"Proceso {rank}: intervalo [{a_local:.2f}, {b_local:.2f}], "
          f"trapecios: {n_local}, resultado local: {resultado_local:.10f}")
    
    # Sincronizar antes de la reducción
    comm.Barrier()
    
    # Reducir los resultados locales al proceso 0
    resultado_global = comm.reduce(resultado_local, op=MPI.SUM, root=0)
    
    # Finalizar medición de tiempo
    fin_tiempo = time.time()
    tiempo_total = fin_tiempo - inicio_tiempo
    
    # Solo el proceso 0 imprime el resultado final
    if rank == 0:
        print()
        print("=== Resultados Finales ===")
        print(f"Resultado de la integral: {resultado_global:.10f}")
        print(f"Tiempo total de ejecución: {tiempo_total:.6f} segundos")
        print()
        
        # Valor teórico de la integral
        # ∫(x^2 + 2x + 1)dx = [x^3/3 + x^2 + x] de 0 a 10
        valor_teorico = (b_global**3/3 + b_global**2 + b_global) - (a_global**3/3 + a_global**2 + a_global)
        print(f"Valor teórico: {valor_teorico:.10f}")
        print(f"Error absoluto: {abs(resultado_global - valor_teorico):.2e}")
        print(f"Error relativo: {abs(resultado_global - valor_teorico) / valor_teorico * 100:.6f}%")
        
        # Comparación con versión secuencial (aproximada)
        print()
        print("=== Análisis de Paralelización ===")
        print(f"Procesos utilizados: {size}")
        
        # Estimación del tiempo secuencial (aproximada)
        tiempo_secuencial_estimado = tiempo_total * size
        speedup_estimado = tiempo_secuencial_estimado / tiempo_total
        eficiencia_estimada = (speedup_estimado / size) * 100
        
        print(f"Tiempo secuencial estimado: {tiempo_secuencial_estimado:.6f} segundos")
        print(f"Speedup estimado: {speedup_estimado:.2f}x")
        print(f"Eficiencia estimada: {eficiencia_estimada:.1f}%")

if __name__ == "__main__":
    main()
