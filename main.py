import os
import hashlib


# hash del archivo
def hash_file(filename):
    h = hashlib.md5()     # generar el hash del archivo
    with open(filename, "rb") as file:  # abrimos el archivo
        while chunk := file.read(8192):   # leemos en fracmentos de 8kilebytes
            h.update(chunk)
    return h.hexdigest()  # retornamos el hash como cadena hexadecimal


# Encontrar duplicados
def find_duplicates(folder):
    hashes = {}
    for dirpath, _, filenames in os.walk(folder):
        # print(filenames)
        for f in filenames:
            full_path = os.path.join(dirpath, f)
            # print(full_path)
            file_hash = hash_file(full_path)
            # print(file_hash)
            if file_hash in hashes:
                print(f"Se encontraron duplicados: {full_path} = {hashes[file_hash]}")
                delete = input(f"¿Quieres borrar el archivo duplicado {full_path}? (Si/No): ").strip().lower()
                if delete == "si":
                    os.remove(full_path)
                    print(f"Archivo {full_path} borrado")
                else:
                    print(f"Archivo {full_path} no borrado")
            else:
                hashes[file_hash] = full_path
    print(hashes)

find_duplicates("archivos")

