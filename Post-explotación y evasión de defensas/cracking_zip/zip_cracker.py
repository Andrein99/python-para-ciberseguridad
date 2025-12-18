import pyzipper
import argparse
import logging
from tqdm import tqdm

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ZipCracker:
    def __init__(self, ruta_archivo_zip):
        try:
            self.archivo_zip = pyzipper.AESZipFile(ruta_archivo_zip)
        except FileNotFoundError:
            logging.error(f"El archivo {ruta_archivo_zip} no existe.")
            raise
        except pyzipper.BadZipFile:
            logging.error(f"El archivo {ruta_archivo_zip} no es un archivo zip válido.")
            raise
    
    def crack_zip(self, wordlist):
        try:
            with open(wordlist, 'rb') as archivo:
                passwords = archivo.readlines()
        except FileNotFoundError:
            logging.error(f"El archivo {wordlist} no existe.")
            raise
        except Exception as e:
            logging.error(f"Se produjo un error al leer el archivo de passwords '{wordlist}'")
            raise

        logging.info(f"Intentando descifrar el archivo ZIP con una lista de {len(passwords)} passwords...")
        for password in tqdm(passwords, desc="Descifrando", unit="password"):
            try:
                self.archivo_zip.pwd = password.strip()
                self.archivo_zip.extractall()
            except (RuntimeError, pyzipper.BadZipFile, pyzipper.LargeZipFile) as e:
                logging.debug(f"Fallo con {password.strip().decode()}: {str(e)}")
                continue
            else:
                password = password.decode().strip()
                return password
        return None
    
def main():
    parser = argparse.ArgumentParser(description="Descifra un fichero compromido .zip")
    parser.add_argument("zipfile", help="La ruta(path) al archivo .zip")
    parser.add_argument("wordlist", help="La ruta(path) al diccionario de passwords.")
    args = parser.parse_args()

    cracker = ZipCracker(args.zipfile)
    resultado = cracker.crack_zip(args.wordlist)
    if (resultado):
        logging.info(f"[+] Password encontrada: {resultado}")
    else:
        logging.info("[-] No se encontraron coincidencias en la wordlist seleccionada.")

if (__name__ == '__main__'):
    main()
    
