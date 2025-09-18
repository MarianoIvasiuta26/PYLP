#!/bin/bash
# Script para configurar el entorno virtual para OpenMP

echo "=== Configurando entorno virtual para OpenMP ==="

# Crear entorno virtual
python3 -m venv venv_openmp

# Activar entorno virtual
source venv_openmp/bin/activate

# Actualizar pip
pip install --upgrade pip

# Instalar dependencias
pip install -r requirements.txt

echo "=== Entorno virtual configurado ==="
echo "Para activar el entorno virtual, ejecuta:"
echo "source venv_openmp/bin/activate"
echo ""
echo "Para ejecutar el programa:"
echo "python integral_openmp.py"
echo ""
echo "Para desactivar el entorno virtual:"
echo "deactivate"
