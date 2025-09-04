import sqlite3

DB_NAME = "inventario.db"

def crear_tabla():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def agregar_producto_db(producto):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO productos (id, nombre, cantidad, precio) VALUES (?, ?, ?, ?)",
                   (producto.get_id(), producto.get_nombre(), producto.get_cantidad(), producto.get_precio()))
    conn.commit()
    conn.close()

def eliminar_producto_db(id_producto):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    conn.commit()
    conn.close()

def actualizar_producto_db(id_producto, cantidad=None, precio=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if cantidad is not None and precio is not None:
        cursor.execute("UPDATE productos SET cantidad=?, precio=? WHERE id=?",
                       (cantidad, precio, id_producto))
    elif cantidad is not None:
        cursor.execute("UPDATE productos SET cantidad=? WHERE id=?",
                       (cantidad, id_producto))
    elif precio is not None:
        cursor.execute("UPDATE productos SET precio=? WHERE id=?",
                       (precio, id_producto))
    conn.commit()
    conn.close()

def obtener_todos():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conn.close()
    return productos

def buscar_por_nombre(nombre):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE nombre LIKE ?", ('%' + nombre + '%',))
    productos = cursor.fetchall()
    conn.close()
    return productos