import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="64571ok.",
        database="gatodb"
    
    )
# potrosjosesito contraseña 123