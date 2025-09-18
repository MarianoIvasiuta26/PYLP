#!/bin/bash
# Script para configurar el entorno virtual para MPI simulado

echo "=== Configurando entorno virtual para MPI Simulado ==="

# Crear entorno virtual
python3 -m venv venv_mpi_simulado

# Activar entorno virtual
source venv_mpi_simulado/bin/activate

# Actualizar pip
pip install --upgrade pip

# Instalar dependencias (solo numpy, sin mpi4py)
pip install -r requirements_simulado.txt

echo "=== Entorno virtual configurado ==="
echo "Para activar el entorno virtual, ejecuta:"
echo "source venv_mpi_simulado/bin/activate"
echo ""
echo "Para ejecutar el programa:"
echo "python integral_mpi_simulado.py"
echo ""
echo "Para desactivar el entorno virtual:"
echo "deactivate"
