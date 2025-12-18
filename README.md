# Python para ciberseguridad
El propósito del repositorio es proporcionar con fines educativos, o de auditorias autorizadas, scripts de Python que tengan utilidad en alguna de las etapas de análisis, explotación, post-explotación de diferentes elementos de ciberseguridad como páginas webs, hosts, o redes.

# Sobre los scripts
Para el uso de un scripts se recomienda crear un entorno virtual(virtual environment). Recomiendo usar venv.
```bash
sudo apt install python3-venv
python -m venv .venv
```
Luego se debe activar el entorno virtual. Si se está en Linux se puede hacer de la siguiente manera:
```bash
source ./.venv/bin/activate
```
Algunos scripts tienen sus propios archivos requirements.txt para los módulos externos utilizados. Para estos archivos se utiliza el siguiente comando desde el entorno virtual para instalar todas sus dependencias:
```bash
pip install -r requirements.txt
```
Adicionalmente, algunos scripts necesitan la creación de un archivo .env en el directorio donde se encuentra el archivo .py a ejecutar. Se debe crear este archivo, y añadir los nombres de las variables de entorno junto a su respectivo valor.
Por ejemplo, si se tiene una API Key de OpenAI para hacer uso de la IA el archivo debe contener algo como:
```
OPEN_AI_API_KEY=<AQUÍ VA SU APIKEY>
```

# Disclaimer
No me hago responsable por el mal uso de los scripts proporcionados. Siempre deben utilizarse en entornos propios, seguros, o con los respectivos permisos de las entidades involucradas en el proceso de auditoría de ciberseguridad.
