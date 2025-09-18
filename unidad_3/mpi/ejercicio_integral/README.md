# Ejercicio: Cálculo de Integral con MPI en Python

## Enunciado

Implementar un programa en Python que calcule la integral definida de la función `f(x) = x² + 2x + 1` en el intervalo `[0, 10]` usando la regla del trapecio con paralelización MPI distribuida.

## Objetivos

- Aprender a usar MPI (Message Passing Interface) en Python con mpi4py
- Entender la distribución de trabajo entre múltiples procesos
- Aprender a usar operaciones de reducción (MPI.SUM)
- Comparar el rendimiento de computación distribuida vs secuencial

## Archivos

- `integral_mpi.py`: Programa principal con implementación MPI (requiere mpi4py)
- `integral_mpi_simulado.py`: Versión simulada que no requiere MPI instalado
- `requirements.txt`: Dependencias para MPI real
- `requirements_simulado.txt`: Dependencias para versión simulada

## Instalación

### Opción A: Versión Simulada (Sin MPI - Recomendado para empezar)

1. Ejecutar el script de configuración:
```bash
./setup_venv_simulado.sh
```

2. Activar el entorno virtual:
```bash
source venv_mpi_simulado/bin/activate
```

3. Ejecutar el programa:
```bash
python integral_mpi_simulado.py
```

4. Desactivar el entorno virtual cuando termines:
```bash
deactivate
```

### Opción B: MPI Real (Requiere instalación de MPI)

1. Ejecutar el script de configuración:
```bash
./setup_venv.sh
```

2. Activar el entorno virtual:
```bash
source venv_mpi/bin/activate
```

3. Instalar MPI en el sistema:
```bash
# Ubuntu/Debian
sudo apt-get install libopenmpi-dev openmpi-bin

# CentOS/RHEL
sudo yum install openmpi-devel
```

4. Ejecutar el programa:
```bash
mpirun -np 4 python integral_mpi.py
```

5. Desactivar el entorno virtual cuando termines:
```bash
deactivate
```

### Opción 2: Instalación directa

1. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

2. Asegurarse de tener MPI instalado en el sistema:
```bash
# Ubuntu/Debian
sudo apt-get install libopenmpi-dev openmpi-bin

# CentOS/RHEL
sudo yum install openmpi-devel
```

## Ejecución

### Ejecutar con 4 procesos:
```bash
mpirun -np 4 python integral_mpi.py
```

### Ejecutar con 8 procesos:
```bash
mpirun -np 8 python integral_mpi.py
```

### Ejecutar en un solo proceso (para comparación):
```bash
mpirun -np 1 python integral_mpi.py
```

## Explicación del Código

### Inicialización MPI
```python
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
```

### Distribución del Trabajo
```python
# Dividir el intervalo entre procesos
intervalo_por_proceso = (b_global - a_global) / size
a_local = a_global + rank * intervalo_por_proceso
b_local = a_global + (rank + 1) * intervalo_por_proceso

# Dividir el número de trapecios entre procesos
n_local = n_global // size
if rank < n_global % size:
    n_local += 1
```

### Reducción de Resultados
```python
# Cada proceso calcula su parte local
resultado_local = integral_trapecio_local(a_local, b_local, n_local)

# Reducir todos los resultados al proceso 0
resultado_global = comm.reduce(resultado_local, op=MPI.SUM, root=0)
```

## Conceptos Clave

1. **MPI_COMM_WORLD**: Comunicador que incluye todos los procesos
2. **rank**: Identificador único de cada proceso (0, 1, 2, ...)
3. **size**: Número total de procesos
4. **comm.Barrier()**: Sincronización de todos los procesos
5. **comm.reduce()**: Operación de reducción (suma en este caso)

## Resultados Esperados

El programa mostrará:
- Información de cada proceso (intervalo asignado, trapecios, resultado local)
- Resultado global de la integral
- Tiempo de ejecución
- Análisis de speedup y eficiencia
- Comparación con el valor teórico

## Valor Teórico

La integral ∫₀¹⁰ (x² + 2x + 1) dx = [x³/3 + x² + x]₀¹⁰ = 1000/3 + 100 + 10 = 1433.333...

## Ejemplo de Salida

```
=== Cálculo de Integral con MPI en Python ===
Función: f(x) = x^2 + 2x + 1
Intervalo: [0, 10]
Método: Regla del trapecio distribuida

Número de procesos MPI: 4
Número total de trapecios: 1,000,000

Proceso 0: intervalo [0.00, 2.50], trapecios: 250000, resultado local: 89.5833333333
Proceso 1: intervalo [2.50, 5.00], trapecios: 250000, resultado local: 520.8333333333
Proceso 2: intervalo [5.00, 7.50], trapecios: 250000, resultado local: 651.0416666667
Proceso 3: intervalo [7.50, 10.00], trapecios: 250000, resultado local: 171.8750000000

=== Resultados Finales ===
Resultado de la integral: 1433.3333333333
Tiempo total de ejecución: 0.123456 segundos

Valor teórico: 1433.3333333333
Error absoluto: 0.00e+00
Error relativo: 0.000000%
```

## Tareas Adicionales

1. Modificar la función `funcion_a_integrar` para integrar otras funciones
2. Cambiar los límites de integración `a_global` y `b_global`
3. Ajustar el número total de trapecios `n_global`
4. Experimentar con diferentes números de procesos
5. Implementar una versión que distribuya los trapecios de manera diferente

## Comandos Útiles

### Ver información de MPI:
```bash
mpirun --version
```

### Ejecutar en múltiples nodos (si tienes un cluster):
```bash
mpirun -np 8 --hostfile hosts.txt python integral_mpi.py
```

### Ejecutar con información de debug:
```bash
mpirun -np 4 --mca btl_base_verbose 30 python integral_mpi.py
```
