from cryptography.fernet import Fernet

key = b'MK8M-cQC_UkvoBTkmZU6y4eae9W6hVyPeMb55bLnXSk='

fernet = Fernet(key)

def encrypt(value):
    return fernet.encrypt(value.encode()).decode()

def decrypt(value):
    return fernet.decrypt(value.encode()).decode()