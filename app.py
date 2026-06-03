from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'super_secret_key'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'bd_academica'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor' # Para obtener diccionarios en lugar de tuplas

mysql = MySQL(app)

@app.route('/')
def index():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM cursos")
    cursos = cursor.fetchall()
    cursor.close()
    return render_template('index.html', cursos=cursos)

@app.route('/crear')
def create():
    return render_template('create.html')

@app.route('/guardar', methods=['POST'])
def store():
    if request.method == 'POST':
        nombre_curso = request.form['nombre_curso']
        instructor = request.form['instructor']
        creditos = request.form['creditos']
        cupo_maximo = request.form['cupo_maximo']
        
        cursor = mysql.connection.cursor()
        cursor.execute("INSERT INTO cursos (nombre_curso, instructor, creditos, cupo_maximo) VALUES (%s, %s, %s, %s)",
                       (nombre_curso, instructor, creditos, cupo_maximo))
        mysql.connection.commit()
        cursor.close()
        flash('Curso agregado satisfactoriamente')
        return redirect(url_for('index'))

@app.route('/editar/<int:id>')
def edit(id):
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM cursos WHERE id = %s", (id,))
    curso = cursor.fetchone()
    cursor.close()
    return render_template('edit.html', curso=curso)

@app.route('/actualizar/<int:id>', methods=['POST'])
def update(id):
    if request.method == 'POST':
        nombre_curso = request.form['nombre_curso']
        instructor = request.form['instructor']
        creditos = request.form['creditos']
        cupo_maximo = request.form['cupo_maximo']
        
        cursor = mysql.connection.cursor()
        cursor.execute("""
            UPDATE cursos
            SET nombre_curso = %s,
                instructor = %s,
                creditos = %s,
                cupo_maximo = %s
            WHERE id = %s
        """, (nombre_curso, instructor, creditos, cupo_maximo, id))
        mysql.connection.commit()
        cursor.close()
        flash('Curso actualizado satisfactoriamente')
        return redirect(url_for('index'))

@app.route('/eliminar/<int:id>')
def delete(id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM cursos WHERE id = %s", (id,))
    mysql.connection.commit()
    cursor.close()
    flash('Curso eliminado satisfactoriamente')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(port=5000, debug=True)
