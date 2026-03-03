import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

from dotenv import load_dotenv 

#Cargar las variables de entorno
load_dotenv()

#crear instancia
app =  Flask(__name__)

# Configuración de la base de datos PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
#app.config['SQLALCHEMY_DATABASE_URI'] = "URL EXTERNA RENDER"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#Modelo de la base de datos
class Mercancia(db.Model):
    __tablename__ = 'mercancias'
    id_mercancia = db.Column(db.String, primary_key=True)
    nombre = db.Column(db.String)
    color = db.Column(db.String)
    precio = db.Column(db.String)

#endpoint para obtener todo
@app.route('/', methods=['GET'])
def get_mercancias():
    mercancias = Mercancia.query.all()
    lista_mercancias = []
    for mercancia in mercancias:
        lista_mercancias.append({
            'id_mercancia': mercancia.id_mercancia,
            'nombre': mercancia.nombre,
            'color': mercancia.color,
            'precio': mercancia.precio
        })
    return jsonify(lista_mercancias)
    
#endpoint para obtener una mercancia por el id_mercancia
@app.route('/<id_mercancia>', methods=['GET'])
def get_mercancia(id_mercancia):
    mercancia = Mercancia.query.get(id_mercancia)
    if mercancia is None:
        return jsonify ({'msj':'Mercancia no encontrada'})
    return jsonify({
        'id_mercancia': mercancia.id_mercancia,
        'nombre': mercancia.nombre,
        'color': mercancia.color,
        'precio': mercancia.precio,
    })

#endpoint para eliminar una mercancia
@app.route('/<id_mercancia>', methods=['DELETE'])
def delete_mercancia(id_mercancia):
    mercancia = Mercancia.query.get(id_mercancia)
    if mercancia is None:
        return jsonify ({'msj':'Mercancia no encontrada'})
    db.session.delete(mercancia)
    db.session.commit()
    return jsonify({ 'msj':'Mercancia eliminada correctamente'})

#endpoint para agregar una mercancia
@app.route('/', methods=['POST'])
def insert_mercancia():
    data = request.get_json()
    nuevo_mercancia = Mercancia(
        id_mercancia = data['id_mercancia'],
        nombre = data['nombre'],
        color = data['color'],
        precio = data['precio'],
    )
    db.session.add(nuevo_mercancia)
    db.session.commit()
    return jsonify ({'msj':'Mercancia agregada correctamente'})

# endpoint para actualizar una mercancia
@app.route('/<id_mercancia>', methods=['PUT'])
def update_mercancia(id_mercancia):
    mercancia = Mercancia.query.get(id_mercancia)
    if mercancia is None:
        return jsonify({'msg': 'Mercancia no encontrada'})

    data = request.get_json()

    if "nombre" in data:
        mercancia.nombre = data['nombre']
    if "color" in data:
        mercancia.color = data['color']
    if "precio" in data:
        mercancia.precio = data['precio']

    db.session.commit()
    return jsonify({'msg': 'Mercancia actualizada correctamente'})
    
if __name__ == '__main__':
    app.run(debug=True)