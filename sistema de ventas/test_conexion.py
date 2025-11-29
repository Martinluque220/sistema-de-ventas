import mysql.connector

try:
    conexion = mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='',  # si tu root tiene contraseña, ponela
        database='sistema_ventas'
    )
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    for fila in cursor.fetchall():
        print(fila)
    conexion.close()
except Exception as e:
    print("Error al conectar:", e)