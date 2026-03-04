from cryptography.fernet import Fernet
import os


def load_key():
    return open("key.key", "rb").read()


def decripty_file(local_file, key):
    f = Fernet(key)
    with open(local_file) as file:
        data = file.read()
        decrypted_file = f.decrypt(data)
    with open(local_file, "wb") as file:
        file.write(decrypted_file)


def find_files(directory):
    li = []
    for root, __, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            if name != "ransoware.py" and not name.endswith(".key"):
                li.append(path)
    return li


def main():
    key = load_key()
    files = find_files("test_files")
    for files in files:
        decripty_file(files, key)
    print("Arquivos restaurados com sucesso")


if __name__ == "__main__":
    main()
