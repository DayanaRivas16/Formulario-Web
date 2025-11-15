import psycopg2
def conectar():
    
    try:
        
        conexion = psycopg2.connect(
            host="localhost"
            database="usuarios"
            user="PostgreSQL 18",
            password="123456"
        )
        print("La conexion fue correcta a la base de datos ")
        return conexion 
    except Exception as e:
        print("error al conectar la base de datos:")