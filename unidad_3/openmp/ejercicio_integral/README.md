# Ejercicio: Cálculo de Integral con OpenMP en Python

## Enunciado

Implementar un programa en Python que calcule la integral definida de la función `f(x) = x² + 2x + 1` en el intervalo `[0, 10]` usando la regla del trapecio con paralelización OpenMP.

## Objetivos

- Aprender a usar paralelización OpenMP en Python con Numba
- Comparar el rendimiento entre versiones secuencial y paralela
- Entender el concepto de speedup y eficiencia en computación paralela
- Aplicar la regla del trapecio para integración numérica

## Archivos

- `integral_openmp.py`: Programa principal con implementación secuencial y paralela
- `requirements.txt`: Dependencias necesarias

## Instalación

### Opción 1: Usando entorno virtual (Recomendado)

1. Ejecutar el script de configuración:
```bash
./setup_venv.sh
```

2. Activar el entorno virtual:
```bash
source venv_openmp/bin/activate
```

3. Ejecutar el programa:
```bash
python integral_openmp.py
```

4. Desactivar el entorno virtual cuando termines:
```bash
deactivate
```

### Opción 2: Instalación directa

1. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python integral_openmp.py
```

## Explicación del Código

### Función a Integrar
```python
def funcion_a_integrar(x):
    return x**2 + 2*x + 1
```

### Regla del Trapecio Paralela
```python
@jit(nopython=True, parallel=True)
def integral_trapecio_paralela(a, b, n):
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
```

### Conceptos Clave

1. **Numba JIT**: Compilación justo a tiempo para acelerar el código Python
2. **prange**: Equivalente a `#pragma omp parallel for` en C/C++
3. **Regla del trapecio**: Método numérico para aproximar integrales definidas

## Resultados Esperados

El programa mostrará:
- Resultado de la versión secuencial
- Resultado de la versión paralela (primera y segunda ejecución)
- Análisis de speedup y eficiencia
- Comparación con el valor teórico de la integral

## Valor Teórico

La integral ∫₀¹⁰ (x² + 2x + 1) dx = [x³/3 + x² + x]₀¹⁰ = 1000/3 + 100 + 10 = 1433.333...

## Tareas Adicionales

1. Modificar la función `funcion_a_integrar` para integrar otras funciones
2. Cambiar los límites de integración `a` y `b`
3. Ajustar el número de trapecios `n` para ver el efecto en la precisión
4. Experimentar con diferentes números de hilos usando variables de entorno

## Variables de Entorno

Para controlar el número de hilos:
```bash
export NUMBA_NUM_THREADS=4
python integral_openmp.py
```
