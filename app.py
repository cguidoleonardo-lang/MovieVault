import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DATABASE = 'movies.db'

def get_db_connection():
    """Establece y devuelve una conexión a la base de datos SQLite."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Permite acceder a las columnas por nombre como un diccionario
    return conn

def init_db():
    """Crea la tabla de películas si no existe en la base de datos."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT NOT NULL,
            year INTEGER,
            rating INTEGER,
            review TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Inicializar la base de datos al arrancar la aplicación
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    """Muestra la bóveda de películas y procesa el formulario para añadir nuevas."""
    conn = get_db_connection()
    
    if request.method == 'POST':
        # Obtener los datos del formulario
        title = request.form['title']
        director = request.form['director']
        year = request.form['year']
        rating = request.form['rating']
        review = request.form['review']
        
        # Insertar la nueva película en la base de datos
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO movies (title, director, year, rating, review) VALUES (?, ?, ?, ?, ?)',
            (title, director, year, rating, review)
        )
        conn.commit()
        conn.close()
        
        return redirect(url_for('index'))
    
    # Si es una petición GET, recuperamos todas las películas
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movies ORDER BY id DESC')
    movies = cursor.fetchall()
    conn.close()
    
    # Renderizamos la plantilla pasando la lista de películas
    return render_template('index.html', movies=movies)

@app.route('/delete/<int:movie_id>', methods=['POST'])
def delete_movie(movie_id):
    """Elimina una película de la bóveda usando su ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM movies WHERE id = ?', (movie_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
