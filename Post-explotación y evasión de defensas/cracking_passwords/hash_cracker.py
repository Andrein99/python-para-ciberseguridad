import hashlib
import logging
import bcrypt
from passlib.hash import scrypt, argon2
import argparse
from tqdm import tqdm

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class hashCracker:
    # supported_hashes_to_show = ["blake2b", "blake2s", "md5", "sha1", "sha224", "sha3_256",
    #                             "sha3_384", "sha3_512", "sha512", "bcrypt", "scrypt", "argon2"]
    def __init__(self):
        self.supported_hashes = {
            "blake2b": hashlib.blake2b,
            "blake2s": hashlib.blake2s,
            "md5": hashlib.md5,
            "sha1": hashlib.sha1,
            "sha256": hashlib.sha256,
            "sha224": hashlib.sha224,
            "sha3_256": hashlib.sha3_256,
            "sha3_384": hashlib.sha3_384,
            "sha3_512": hashlib.sha3_512,
            "sha512": hashlib.sha512,
            "bcrypt": bcrypt.hashpw,
            "scrypt": scrypt.encrypt,
            "argon2": argon2.using()
        }

    def crack_hash(self, hash_value, wordlist_path, hash_type):
        if (hash_type not in self.supported_hashes):
            raise ValueError(f"Tipo de hash no soportado: {hash_type}. Los tipos soportados son: {list(self.supported_hashes)}")
        
        total_lines = sum(1 for _ in open(wordlist_path, 'r', encoding='latin-1'))
        logging.info(f"Intentando descifrar el hash '{hash_value}' usando '{hash_type}' con una lista de {total_lines} passwords...")

        with open(wordlist_path, 'r', encoding='latin-1') as file:
            for line in tqdm(file, desc="Descifrando", total=total_lines):
                password = line.strip()
                if (hash_type == 'bcrypt' and bcrypt.checkpw(password.encode(), hash_value.encode())):
                    return password
                elif (hash_type == 'scrypt' and scrypt.verify(password, hash_value)):
                    return password
                elif (hash_type == 'argon2' and argon2.verify(password, hash_value)):
                    return password
                else:
                    hash_function = self.supported_hashes[hash_type]
                    if (hash_function(password.encode()).hexdigest() == hash_value):
                        return password
                    
        return None
    
def main():
    parser = argparse.ArgumentParser(description="Descifra un hash de una password.")
    parser.add_argument('-hash', help='El hash a descifrar')
    parser.add_argument('-w', '--wordlist', help='La ruta (path) a la lista de passwords')
    parser.add_argument('--hash-type', help=f'El tipo de hash que se debe utilizar', default='md5')
    args = parser.parse_args()

    cracker = hashCracker()
    result = cracker.crack_hash(args.hash, args.wordlist, args.hash_type)
    if (result):
        logging.info(f"[*] Password encontrada: {result}")
    else:
        logging.info("[-] No se encontraron coincidencias.")

if (__name__ == '__main__'):
    main()
    