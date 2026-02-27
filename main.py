from entities.user import User
from getpass import getpass
def register_user():
    name = input("nombre: ")
    account = input("cuenta: ")
    curp = input("curp: ")
    password = getpass("contraseña: ")
#algo esta mal
    if User.check_account_exists(account):
        print("La cuenta ya existe.")
        return
    else:
        print("ingrese la misma curp y contraseña para confirmar")
        curp = input("curp: ")
        password = getpass("contraseña: ")
        User.insert(name, curp, account, password)

    

def view_users():
    users = User.get_user()
    for user in users:
        print(f"ID: {user.id}, Nombre: {user.name}, Cuenta: {user.account}, Curp: {user.curp}, Contraseña: {user.password}")    
def login():
    account = input("cuenta: ")
    password = getpass("contraseña: ")

    user = User.get_user_by_account(account)

    if user and user.password == password:
        return True
    else:
        return False

if __name__ == "__main__":
    print("-------------------------------------------------------------------------------------------")
    print("inicio de sesion")
    
    if login():
        print("Seleccione una opcion del menu:")
        print("1. registrar usuario")
        print("2. consultrar usuario")
        print("3. salir")
        opcion = int(input())
        if opcion == 1:
            register_user()
        elif opcion == 2:
            view_users()
        else:
            print("saliendo del programa")
            
    