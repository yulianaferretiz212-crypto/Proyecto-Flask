from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_mysqldb import MySQL

app = Flask(__name__)

CORS(app, origins=[ "*" ])

# Configuración de la base de datos MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '2005'
app.config['MYSQL_DB'] = 'alumnosProgweb'
app.config['MYSQL_CHARSET'] = 'latin1'

# Inicializar extensión
mysql = MySQL(app)

# ENDPOINT 
@app.route("/alumnos")
def getAlumnos():
    alumnos = [
    {
        'id': 1,
        'nombre' : 'Persona1',
        'carrera' : 'Ing. Informatica',
        'numControl' : '212200002',
        'foto' : 'foto.jpg'
    },
    {
        'id': 2,
        'nombre' : 'Persona2',
        'carrera' : 'Ing. Sistemas',
        'numControl' : '212200002',
        'foto' : 'foto.jpg'
    },
    {
        'id': 3,
        'nombre' : 'Persona3',
        'carrera' : 'Ing. Industrial',
        'numControl' : '212200002',
        'foto' : 'foto.jpg'
    }
]


    # respuesta | cuerpo de respuesta | codigo de respuesta o status code
    return jsonify( alumnos ), 200


@app.route("/")
def hello_world():
    return "<p>Hola desde Flask!</p>"

@app.route("/alumno")
def getAlumno():
    nombre_param = request.args.get( 'nombre')

    datosAlumno = {
        'nombre_buscado' : nombre_param
    }

    # respuesta | cuerpo de respuesta | codigo de respuesta o status code
    return jsonify( datosAlumno ), 404


@app.route("/alumno", methods=[ 'POST' ] )
def registrarAlumno():

    solicitud = request.get_json()

    nombre = solicitud.get( 'nombre' )
    carrera = solicitud.get( 'carrera' )
    numControl = solicitud.get( 'numControl' )

    # PROCESO PARA REGISTRAR AL ALUMNO

    datos = {
        'nombre' : nombre,
        'carrera' : carrera,
        'numControl' : numControl
    }

    return jsonify( datos ), 200

@app.route('/bd')
def index():
    # Crear un cursor para ejecutar consultas
    cur = mysql.connection.cursor()
    
    # Ejecutar una consulta
    cur.execute('SELECT * FROM Alumno')
    data = cur.fetchall()

    alumnos = []
    for alumno in data:
        alumnos.append ({
            'id': int(alumno[0]),
            'nombre' : str(alumno[1]),
            'carrera' : str(alumno[2]),
            'numControl' :str(alumno[3]),
            'estado': bool(alumno[4]),
            'foto' : 'assets/img/images.jpg'
        })
    
    # Cerrar el cursor
    cur.close()
    # return str(data)

    return jsonify( alumnos ), 200

@app.route('/bd/detalle')
def getEstudiante():
    id = request.args.get('id')
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM Alumno WHERE id = %s',(id,))
    alumno = cur.fetchone()
    cur.close()

    return jsonify({
        'id': int(alumno[0]),
        'nombre': str(alumno[1]),
        'carrera': str(alumno[2]),
        'numControl': str(alumno[3]),
        'estado': bool(alumno[4]),
        'foto': 'assets/img/images.jpg'
    }), 200

if __name__ == '__main__':
    app.run(debug=True)



# flask --app api run

# como hacer click en un elemento para que nos rediccione a otra pantalla dnode
# nos lleve a otros datos de un alumno