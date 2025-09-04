from flask import Flask, render_template, request, redirect, url_for
from models import Producto, Inventario
import database

app = Flask(__name__)
inventario = Inventario()
database.crear_tabla()

@app.route('/')
def index():
    productos_db = database.obtener_todos()
    return render_template('index.html', productos=productos_db)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        id_producto = int(request.form['id'])
        nombre = request.form['nombre']
        cantidad = int(request.form['cantidad'])
        precio = float(request.form['precio'])
        p = Producto(id_producto, nombre, cantidad, precio)
        inventario.agregar_producto(p)
        database.agregar_producto_db(p)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/update/<int:id_producto>', methods=['GET', 'POST'])
def update(id_producto):
    if request.method == 'POST':
        cantidad = request.form.get('cantidad')
        precio = request.form.get('precio')
        database.actualizar_producto_db(
            id_producto,
            cantidad=int(cantidad) if cantidad else None,
            precio=float(precio) if precio else None
        )
        return redirect(url_for('index'))
    return render_template('update.html', id_producto=id_producto)

@app.route('/delete/<int:id_producto>')
def delete(id_producto):
    database.eliminar_producto_db(id_producto)
    return redirect(url_for('index'))

@app.route('/search', methods=['GET', 'POST'])
def search():
    productos = []
    if request.method == 'POST':
        nombre = request.form['nombre']
        productos = database.buscar_por_nombre(nombre)
    return render_template('search.html', productos=productos)

if __name__ == '__main__':
    app.run(debug=True)