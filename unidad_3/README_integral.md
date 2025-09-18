# Ejemplos de Integración Numérica con Paralelización

Este directorio contiene ejemplos de cálculo de integrales usando diferentes técnicas de paralelización en Python.

## Ejercicios Disponibles

### 1. OpenMP (Paralelización de Memoria Compartida)
**Ubicación**: `openmp/ejercicio_integral/`

- **Archivo**: `integral_openmp.py`
- **Tecnología**: Numba con paralelización OpenMP
- **Características**:
  - Paralelización a nivel de hilos (threads)
  - Memoria compartida entre hilos
  - Compilación JIT para optimización
  - Comparación secuencial vs paralela

**Ejecución**:
```bash
cd openmp/ejercicio_integral/
pip install -r requirements.txt
python integral_openmp.py
```

### 2. MPI (Paralelización de Memoria Distribuida)
**Ubicación**: `mpi/ejercicio_integral/`

- **Archivo**: `integral_mpi.py`
- **Tecnología**: mpi4py (MPI para Python)
- **Características**:
  - Paralelización a nivel de procesos
  - Memoria distribuida entre procesos
  - Comunicación explícita entre procesos
  - Distribución automática del trabajo

**Ejecución**:
```bash
cd mpi/ejercicio_integral/
pip install -r requirements.txt
mpirun -np 4 python integral_mpi.py
```

## Problema a Resolver

Ambos ejemplos calculan la integral definida:

**∫₀¹⁰ (x² + 2x + 1) dx**

### Método: Regla del Trapecio

La regla del trapecio aproxima la integral dividiendo el intervalo en trapecios:

```
∫[a,b] f(x) dx ≈ h/2 * [f(a) + 2f(a+h) + 2f(a+2h) + ... + 2f(b-h) + f(b)]
```

Donde `h = (b-a)/n` y `n` es el número de trapecios.

### Valor Teórico

La integral exacta es:
```
∫₀¹⁰ (x² + 2x + 1) dx = [x³/3 + x² + x]₀¹⁰ = 1000/3 + 100 + 10 = 1433.333...
```

## Comparación de Tecnologías

| Aspecto | OpenMP (Numba) | MPI (mpi4py) |
|---------|----------------|--------------|
| **Paralelización** | Hilos (threads) | Procesos |
| **Memoria** | Compartida | Distribuida |
| **Comunicación** | Implícita | Explícita |
| **Escalabilidad** | Limitada por núcleos | Limitada por nodos |
| **Complejidad** | Baja | Media |
| **Uso típico** | Multi-core, single node | Multi-node, clusters |

## Objetivos de Aprendizaje

1. **Entender la diferencia** entre paralelización de memoria compartida y distribuida
2. **Aprender a implementar** algoritmos paralelos en Python
3. **Medir el rendimiento** y calcular speedup/eficiencia
4. **Comparar tecnologías** de paralelización
5. **Aplicar métodos numéricos** para resolución de problemas matemáticos

## Requisitos del Sistema

### Para OpenMP:
- Python 3.7+
- Numba
- NumPy

### Para MPI:
- Python 3.7+
- mpi4py
- NumPy
- OpenMPI o MPICH instalado en el sistema

## Instalación Rápida

### Usando entornos virtuales (Recomendado)

```bash
# Configurar OpenMP
cd openmp/ejercicio_integral/
./setup_venv.sh
source venv_openmp/bin/activate
python integral_openmp.py
deactivate

# Configurar MPI
cd ../../mpi/ejercicio_integral/
./setup_venv.sh
source venv_mpi/bin/activate
mpirun -np 4 python integral_mpi.py
deactivate
```

### Instalación directa

```bash
# Instalar dependencias para OpenMP
cd openmp/ejercicio_integral/
pip install -r requirements.txt

# Instalar dependencias para MPI
cd ../../mpi/ejercicio_integral/
pip install -r requirements.txt

# Instalar MPI (Ubuntu/Debian)
sudo apt-get install libopenmpi-dev openmpi-bin
```

## Experimentos Sugeridos

1. **Variar el número de trapecios** para ver el efecto en la precisión
2. **Cambiar la función** a integrar (ej: sin(x), e^x, etc.)
3. **Modificar los límites** de integración
4. **Comparar rendimiento** entre OpenMP y MPI
5. **Experimentar con diferentes números** de hilos/procesos
6. **Implementar otros métodos** de integración numérica (Simpson, etc.)

## Referencias

- [Numba Documentation](https://numba.pydata.org/)
- [mpi4py Documentation](https://mpi4py.readthedocs.io/)
- [OpenMP Specification](https://www.openmp.org/)
- [MPI Standard](https://www.mpi-forum.org/)
