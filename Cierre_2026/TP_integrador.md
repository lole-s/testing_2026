# Trabajo práctico integrador — Testing 2026

**Modalidad:** individual · **Tiempo:** 80–120 minutos

## Situación
Una boletería necesita verificar su programa antes de publicarlo. Tu tarea es probarlo, corregirlo y documentar los cambios.

Requisitos: edades enteras de 0 a 120. Menores de 12 pagan $3000; de 12 a 17 pagan $4000; desde 18 pagan $5000. Los estudiantes tienen 10% de descuento. Las edades fuera del rango deben devolver None.

## 1. Preparación (Eje 1)
Creá una carpeta nueva en VS Code. Copiá el siguiente código en entradas.py, sin corregirlo todavía.

```python
def precio_entrada(edad, estudiante):
    if edad < 0:
        return None
    if edad <= 12:
        precio = 3000
    elif edad < 18:
        precio = 4000
    else:
        precio = 5000
    if estudiante:
        precio = precio * 0.80
    return precio

if __name__ == "__main__":
    edad = int(input("Edad: "))
    estudiante = input("¿Estudiante? (s/n): ") == "s"
    print(precio_entrada(edad, estudiante))
```

Creá README.md con título, nombre y descripción. Ejecutá git init, git add . y git commit -m "Version inicial".

## 2. Probar (Eje 3)
Antes de corregir, diseñá al menos seis casos que cubran edades 11, 12, 17, 18, una edad inválida superior a 120 y un estudiante. Podés combinar condiciones. En el README completá una tabla:

| Edad | Estudiante | Esperado | Obtenido | Pasa |
|---|---|---|---|---|

Ejecutá python entradas.py para cada caso. Registrá los resultados reales. Identificá al menos dos defectos y explicá qué requisito incumplen.

## 3. Corregir y verificar
Corregí los defectos encontrados, sin cambiar los requisitos. Registrá las correcciones con git add entradas.py y git commit -m "Corrijo defectos".

Creá pruebas.py. Ejemplo de sintaxis:
```python
from entradas import precio_entrada
assert precio_entrada(11, False) == 3000
```
Agregá asserts para los casos de tu tabla. Ejecutá python pruebas.py. Si aparece AssertionError, revisá el caso y el código. Si no aparece ningún error, las comprobaciones escritas pasaron. Registrá las pruebas y el README con otro commit.

## 4. Redes (Eje 2)
Imaginá que la boletería funciona en una web alojada en un servidor con IP 192.168.1.35 y puerto 8000. Escribí la URL HTTP y dibujá el recorrido de una solicitud y su respuesta. Identificá cliente, servidor, IP, puerto y HTTP. Explicá si un ping exitoso demuestra que el cálculo del precio es correcto.

## 5. Entrega y defensa
Mostrá los archivos, git log --oneline y la ejecución de pruebas.py. Explicá un caso límite, un defecto y su corrección. No hace falta crear una web real ni instalar frameworks.

**Evaluación:** Git y documentación (2), casos de prueba (2), diagnóstico (2), corrección y asserts (2), redes (1), defensa (1).
