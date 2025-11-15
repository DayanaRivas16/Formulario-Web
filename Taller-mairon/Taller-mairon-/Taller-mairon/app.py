from flask import Flask, render_template, request
from Conexion import conectar

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('formulario.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO registros (nombre, apellido, direccion, telefono, correo, mensaje)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        request.form['nombre'],
        request.form['apellido'],
        request.form['direccion'],
        request.form['telefono'],
        request.form['correo'],
        request.form['mensaje']
    ))
    conexion.commit()
    cursor.close()
    conexion.close()
    return "Datos guardados correctamente "

if __name__ == '__main__':
    app.run(debug=True)