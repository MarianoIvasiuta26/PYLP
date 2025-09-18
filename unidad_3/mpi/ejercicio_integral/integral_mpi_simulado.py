#!/usr/bin/env python3
"""
Versión simulada de MPI en Python para resolver una integral usando la regla del trapecio.
Esta versión simula el comportamiento de MPI sin requerir la instalación de mpi4py.
Calcula la integral de f(x) = x^2 + 2x + 1 en el intervalo [0, 10]
"""

import numpy as np
import time
import multiprocessing as mp
from multiprocessing import Process, Queue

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

def worker_process(rank, size, a_global, b_global, n_global, result_queue):
    """
    Función que ejecuta cada proceso worker (simula un proceso MPI)
    """
    # Dividir el trabajo entre procesos (igual que en MPI)
    intervalo_por_proceso = (b_global - a_global) / size
    a_local = a_global + rank * intervalo_por_proceso
    b_local = a_global + (rank + 1) * intervalo_por_proceso
    
    # Dividir el número de trapecios entre procesos
    n_local = n_global // size
    if rank < n_global % size:
        n_local += 1
    
    # Calcular la parte local de la integral
    resultado_local = integral_trapecio_local(a_local, b_local, n_local)
    
    # Imprimir información del proceso
    print(f"Proceso {rank}: intervalo [{a_local:.2f}, {b_local:.2f}], "
          f"trapecios: {n_local}, resultado local: {resultado_local:.10f}")
    
    # Enviar resultado a la cola (simula MPI_Send)
    result_queue.put((rank, resultado_local))

def main():
    """
    Función principal que ejecuta el cálculo de la integral simulando MPI
    """
    print("=== Cálculo de Integral con MPI Simulado en Python ===")
    print("Función: f(x) = x^2 + 2x + 1")
    print("Intervalo: [0, 10]")
    print("Método: Regla del trapecio distribuida (simulando MPI)")
    print()
    
    # Parámetros de integración
    a_global = 0.0  # límite inferior global
    b_global = 10.0  # límite superior global
    n_global = 1000000  # número total de trapecios
    
    # Número de procesos (simulando MPI)
    size = 4  # Puedes cambiar este número
    
    print(f"Número total de trapecios: {n_global:,}")
    print(f"Número de procesos simulados: {size}")
    print()
    
    # Iniciar medición de tiempo
    inicio_tiempo = time.time()
    
    # Crear cola para resultados (simula comunicación MPI)
    result_queue = Queue()
    
    # Crear y lanzar procesos (simula MPI_Comm_spawn)
    procesos = []
    for rank in range(size):
        p = Process(target=worker_process, 
                   args=(rank, size, a_global, b_global, n_global, result_queue))
        procesos.append(p)
        p.start()
    
    # Esperar a que terminen todos los procesos (simula MPI_Barrier)
    for p in procesos:
        p.join()
    
    # Recopilar resultados (simula MPI_Gather)
    resultados = []
    while not result_queue.empty():
        rank, resultado = result_queue.get()
        resultados.append((rank, resultado))
    
    # Ordenar resultados por rank
    resultados.sort(key=lambda x: x[0])
    
    # Sumar todos los resultados (simula MPI_Reduce con MPI_SUM)
    resultado_global = sum(resultado for _, resultado in resultados)
    
    # Finalizar medición de tiempo
    fin_tiempo = time.time()
    tiempo_total = fin_tiempo - inicio_tiempo
    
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
    
    # Análisis de paralelización
    print()
    print("=== Análisis de Paralelización ===")
    print(f"Procesos utilizados: {size}")
    
    # Estimación del tiempo secuencial
    tiempo_secuencial_estimado = tiempo_total * size
    speedup_estimado = tiempo_secuencial_estimado / tiempo_total
    eficiencia_estimada = (speedup_estimado / size) * 100
    
    print(f"Tiempo secuencial estimado: {tiempo_secuencial_estimado:.6f} segundos")
    print(f"Speedup estimado: {speedup_estimado:.2f}x")
    print(f"Eficiencia estimada: {eficiencia_estimada:.1f}%")
    
    print()
    print("=== Comparación con Versión Secuencial ===")
    
    # Ejecutar versión secuencial para comparar
    inicio_secuencial = time.time()
    resultado_secuencial = integral_trapecio_local(a_global, b_global, n_global)
    tiempo_secuencial = time.time() - inicio_secuencial
    
    print(f"Resultado secuencial: {resultado_secuencial:.10f}")
    print(f"Tiempo secuencial real: {tiempo_secuencial:.6f} segundos")
    
    if tiempo_secuencial > 0:
        speedup_real = tiempo_secuencial / tiempo_total
        print(f"Speedup real: {speedup_real:.2f}x")
        print(f"Eficiencia real: {(speedup_real / size) * 100:.1f}%")

if __name__ == "__main__":
    main()
