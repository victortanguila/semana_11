class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # Métodos GET y SET
    def get_id(self):
        return self.id_producto
    
    def get_nombre(self):
        return self.nombre
    
    def get_cantidad(self):
        return self.cantidad
    
    def get_precio(self):
        return self.precio

    def set_cantidad(self, nueva_cantidad):
        self.cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        self.precio = nuevo_precio


class Inventario:
    def __init__(self):
        # Diccionario: clave = ID producto, valor = objeto Producto
        self.productos = {}

    def agregar_producto(self, producto):
        if producto.get_id() in self.productos:
            return False  # ya existe
        self.productos[producto.get_id()] = producto
        return True

    def eliminar_producto(self, id_producto):
        return self.productos.pop(id_producto, None)

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        if id_producto not in self.productos:
            return False
        if nueva_cantidad is not None:
            self.productos[id_producto].set_cantidad(nueva_cantidad)
        if nuevo_precio is not None:
            self.productos[id_producto].set_precio(nuevo_precio)
        return True

    def buscar_producto(self, nombre):
        return [p for p in self.productos.values() if nombre.lower() in p.get_nombre().lower()]

    def mostrar_todos(self):
        return list(self.productos.values())