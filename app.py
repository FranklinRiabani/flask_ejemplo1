from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# configuración de la base de datos sqlite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'

db = SQLAlchemy(app)

# definición del modelo de datos tarea
class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200), nullable=True)
    completada = db.Column(db.Boolean, default=False)

# Crear las tablas automáticamente si no existen
with app.app_context():
    db.create_all()


@app.route('/')
def hello_world():
    equipos_cuartos = ['Francia', 'Argentina', 'Maruecos','Belgica','España','Inglaterra','Noruega','Suiza']
    return render_template('index.html', equipos_cuartos=equipos_cuartos)

@app.route('/hola')
def hola():
    return '¡Hola, UPDS segunda vez!'