#!/bin/bash
# Script para configurar el entorno virtual para MPI

echo "=== Configurando entorno virtual para MPI ==="

# Crear entorno virtual
python3 -m venv venv_mpi

# Activar entorno virtual
source venv_mpi/bin/activate

# Actualizar pip
pip install --upgrade pip

# Instalar dependencias
pip install -r requirements.txt

echo "=== Entorno virtual configurado ==="
echo "Para activar el entorno virtual, ejecuta:"
echo "source venv_mpi/bin/activate"
echo ""
echo "Para ejecutar el programa:"
echo "mpirun -np 4 python integral_mpi.py"
echo ""
echo "Para desactivar el entorno virtual:"
echo "deactivate"
