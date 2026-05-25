@echo off
echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo Iniciando o sistema de Teoria de Filas...
streamlit run app.py

pause
