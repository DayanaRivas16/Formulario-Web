from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

# Conexión 
def conectar_db():
    return psycopg2.connect(
        host="localhost",
        database="formulario_db",
        user="Postgre18",   
        password='123456',  
        port= 5432
    )

@app.route('/')
def formulario():
    return render_template('formulario.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    nombre = request.form('nombre')
    apellido = request.form['apellido']
    direccion = request.form['direccion']
    telefono = request.form['telefono']
    correo = request.form['correo']
    mensaje = request.form['mensaje']

    conexion = conectar_db()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO registros (nombre, apellido, direccion, telefono, correo, mensaje)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (nombre, apellido, direccion, telefono, correo, mensaje))
    conexion.commit()
    cursor.close()
    conexion.close()

    return "el registro se guardo bien en la base de datos."

if __name__ == '__main__':
    app.run(debug=True)