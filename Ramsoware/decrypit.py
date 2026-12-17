import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

from cryptography.fernet import Fernet

def load_key():
    return open(os.path.join(BASE_DIR, "encryption_key.key"), "rb").read()

def decrypt_file(file_path, key):
    fernet = Fernet(key)
    with open(file_path, "rb") as file:
        encrypted_data = file.read()
    decrypted_data = fernet.decrypt(encrypted_data)
    with open(file_path, "wb") as file:
        file.write(decrypted_data)

def find_files_to_decrypt(directory):
    list_of_files = []
    for raiz, _, arquivos in os.walk(directory):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != os.path.basename(__file__) and not nome.endswith(".key"):  # Evitar descriptografar o próprio script e a chave
                list_of_files.append(caminho)
    return list_of_files

def main():
    target_dir = os.path.join(BASE_DIR, "test_files")
    if not os.path.isdir(target_dir):
        print(f"Erro: pasta não encontrada em {target_dir}")
        return
    key = load_key()
    files_to_decrypt = find_files_to_decrypt(target_dir)
    for file_path in files_to_decrypt:
        decrypt_file(file_path, key)
    print("Arquivos descriptografados com sucesso!")

if __name__ == "__main__":
    main()  
