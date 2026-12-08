# Proyecto Agenda Personal

# Integrantes:
Jose Pedro Handal
Kristabelle Mendez
Yhelenna Mendez

# Librerias necesarias
pip install -r requirements.txt

# Ejecutable Windows
# Clonar el repositorio y entrar a la carpeta
git clone https://github.com/kriimendezz51-afk/Proyecto-Agenda-Personal-Programacion-Multiplataforma
cd Proyecto-Agenda-Personal-Programacion-Multiplataforma
# Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\activate
# Instalar las librerias
pip install -r requirements.txt
# Crear el archivo de configuracion y llenarlo con los datos de la BD
copy config.example.ini config.ini
notepad config.ini
# Ejecutar
python main.py

# Ejecutable Linux
# Instalar paquetes del sistema
sudo apt update
sudo apt install python3-tk python3-venv git
# Clonar el repositorio y entrar a la carpeta
git clone https://github.com/kriimendezz51-afk/Proyecto-Agenda-Personal-Programacion-Multiplataforma
cd Proyecto-Agenda-Personal-Programacion-Multiplataforma
# Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate
# Instalar las librerias
pip install -r requirements.txt
# Crear el archivo de configuracion y llenarlo con los datos de la BD
cp config.example.ini config.ini
nano config.ini
# Ejecutar
python main.py