from abc import ABC, abstractmethod
import hashlib


# Superclass (Abstract Class)
class HashAlgorithm(ABC):
    def __init__(self, input_text):
        self.input_text = input_text

    @abstractmethod
    def hash(self):
        pass


# Subtype MD5
class MD5Hash(HashAlgorithm):
    def hash(self):
        return hashlib.md5(
            self.input_text.encode()
        ).hexdigest()


# Subtype SHA1
class SHA1Hash(HashAlgorithm):
    def hash(self):
        return hashlib.sha1(
            self.input_text.encode()
        ).hexdigest()


# Subtype SHA256
class SHA256Hash(HashAlgorithm):
    def hash(self):
        return hashlib.sha256(
            self.input_text.encode()
        ).hexdigest()


# Subtype SHA512
class SHA512Hash(HashAlgorithm):
    def hash(self):
        return hashlib.sha512(
            self.input_text.encode()
        ).hexdigest()


# Manager class
class HashManager:
    def __init__(self, algorithm):
        self.algorithm = algorithm

    def process_hash(self):
        return self.algorithm.hash()


# Main program
def main():
    print("=== PROGRAM HASHING STRING ===")

    text = input("Masukkan text: ")

    print("\nPilih algoritma hash:")
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. SHA512")

    pilihan = input("Pilih (1/2/3/4): ")

    if pilihan == "1":
        algo = MD5Hash(text)

    elif pilihan == "2":
        algo = SHA1Hash(text)

    elif pilihan == "3":
        algo = SHA256Hash(text)

    elif pilihan == "4":
        algo = SHA512Hash(text)

    else:
        print("Pilihan tidak valid!")
        return

    manager = HashManager(algo)

    hasil = manager.process_hash()

    print("\nText asli :", text)
    print("Hash hasil:", hasil)


if __name__ == "__main__":
    main()