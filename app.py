from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello_world():
    equipos_cuartos = ['Francia', 'Argentina', 'Maruecos','Belgica','España','Inglaterra','Noruega','Suiza']
    return render_template('index.html', equipos_cuartos=equipos_cuartos)

@app.route('/hola')
def hola():
    return '¡Hola, UPDS segunda vez!'