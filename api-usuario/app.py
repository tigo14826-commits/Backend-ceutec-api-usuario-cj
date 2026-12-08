from flask import Flask, jsonify
from conexion import ConexionDB  


app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Admin1234'
app.config['MYSQL_DB'] = 'VENTAS'

db = ConexionDB(
    app.config['MYSQL_HOST'],
    app.config['MYSQL_USER'],
    app.config['MYSQL_PASSWORD'],
    app.config['MYSQL_DB']
)

@app.route('/')
def index():
    return 'Hola Mundo'

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    try:
        cursor = db.obtener_cursor()
        cursor.execute("SELECT idemp, usuario, clave, estado FROM usuario")
        datos = cursor.fetchall()
        usuario = [{
            'idemp': fila[0],
            'usuario': fila[1],
            'clave': fila[2],
            'estado': fila[3]
        } for fila in datos]
        cursor.close()
        return jsonify({
            'usuarios':usuario,
            'mensaje': 'Usuarios Listados Correctamente',
            'exito': True
        })
    except Exception as e:
        return jsonify({
            'mensaje': f'Error al listar los usuarios: {str(e)}',
            'exito': False
        }),500
        
def leer_usuario_by_id(id):
    try:
        cursor= db.obtener_cursor()
        cursor.execute('SELECT idemp, usuario, clave, estado FROM usuario where idemp=%s',(id,))
        datos=cursor.fetchone()
        if datos !=None:
            return {
                'idemp': datos[0],
                'usuario': datos[1],
                'clave': datos[2],
                'estado': datos[3]
            }
        else:
            return None
    except Exception as e:
        raise e
    
@app.route('/usuarios/<int:id>', methods=['GET'])
def listar_usuario_id(id):
    usuario = leer_usuario_by_id(id)
    if usuario:
        return jsonify({
            "usuario": usuario,
            "mensaje": "Usuario encontrado",
            "exito":True
        })
    else:
        return jsonify({
                    
                    "mensaje": "Usuario no encontrado",
                    "exito":False
                }), 404