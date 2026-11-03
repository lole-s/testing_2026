"""Práctica 3.10: tienda con errores intencionales para depurar."""

# Diccionario: relaciona el nombre de cada producto con su precio.
PRODUCTOS = {
    "teclado": 15000,
    "mouse": 8000,
    "auriculares": 22000,
    "monitor": 95000,
}

# Diccionario anidado: cada usuario se relaciona con otro diccionario
# que guarda su clave y su porcentaje de descuento.
CLIENTES = {
    "ana": {"clave": "1234", "descuento": 20},
    "juan": {"clave": "abcd", "descuento": 10},
    "luis": {"clave": "5678", "descuento": 0},
}


# Comprueba si el usuario existe y si la clave ingresada es correcta.
def login(usuario, clave):
    cliente = CLIENTES.get(usuario)
    return cliente is not None and cliente["clave"] == clave


# Calcula el subtotal y valida que los productos y cantidades sean válidos.
def calcular_subtotal(carrito):
    subtotal = 0
    for producto, cantidad in carrito.items():
        if producto not in PRODUCTOS:
            raise ValueError("Producto inexistente")
        if cantidad < 0:
            raise ValueError("Cantidad inválida")
        subtotal += PRODUCTOS[producto] * cantidad
    return subtotal


# Aplica el descuento correspondiente al cliente.
def aplicar_descuento(subtotal, usuario):
    porcentaje = CLIENTES[usuario]["descuento"]
    if subtotal > 50000:
        porcentaje += 5
    return subtotal * (1 - porcentaje / 100)


# Calcula el costo de envío según el monto recibido.
def calcular_envio(total):
    if total >= 30000:
        return 0
    return 3000


# Coordina el login, el subtotal, los descuentos, el envío y el total final.
def procesar_compra(usuario, clave, carrito):
    if not login(usuario, clave):
        return {"error": "Acceso denegado"}

    subtotal = calcular_subtotal(carrito)
    total = aplicar_descuento(subtotal, usuario)
    envio = calcular_envio(total)

    return {
        "subtotal": subtotal,
        "envio": envio,
        "total": round(total + envio, 2),
    }


if __name__ == "__main__":
    # Para probar otro cliente, cambiar usuario y clave por una combinación válida:
    # ana: "1234" | juan: "abcd" | luis: "5678"
    # También se puede cambiar el carrito para probar distintos casos.
    carrito = {"teclado": 2, "mouse": 1}
    print(procesar_compra("ana", "1234", carrito))
