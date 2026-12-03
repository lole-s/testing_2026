# Cierre práctico — Eje 1: Git y Markdown

**Modalidad:** individual · **Tiempo:** 60 minutos

## 1. Preparar el proyecto
En VS Code abrí una carpeta nueva llamada `cierre_eje1`. Creá `programa.py` con este código:

```python
nombre = input("Nombre: ")
print("Hola", nombre)
```

Creá también `README.md` con un título, tu nombre, una descripción y una lista de instrucciones para ejecutar el programa. Usá Markdown (#, -, **).

Abrí la terminal de VS Code y ejecutá `python programa.py` (o `py programa.py`). Comprobá que funciona.

## 2. Registrar la primera versión
En la terminal, dentro de la carpeta:
```bash
git init
git status
git add .
git commit -m "Proyecto inicial"
git log --oneline
```
Si Git solicita identidad, configurá tu nombre y correo escolar con `git config user.name "Tu nombre"` y `git config user.email "Tu correo"`. Repetí el commit.

## 3. Crear una segunda versión
Modificá el programa para que también pregunte la edad y la muestre. Ejecutalo.
Usá `git status` y `git diff` antes de registrar el cambio. Luego:
```bash
git add programa.py
git commit -m "Agrego edad"
git branch
```
Anotá el nombre de la rama actual. Según la configuración de Git, puede llamarse `main` o `master`.

## 4. Experimentar en otra rama
```bash
git switch -c prueba
```
Modificá el saludo para que diga "Bienvenido a PROA". Probalo y registrá el cambio con git add y git commit. Volvé a la rama original con `git switch NOMBRE` (reemplazá `NOMBRE` por `main` o `master`, según el nombre anotado). Ejecutá el programa nuevamente. ¿Qué saludo aparece? Usá `git log --oneline --all --graph`.

Al volver a la rama original debe aparecer el saludo de esa rama. El cambio realizado en `prueba` no aparece allí porque pertenece únicamente a la rama `prueba`.

## 5. Entrega
Mostrá al docente el README, las dos ramas y los tres commits. Explicá qué diferencia hay entre guardar, agregar al staging y hacer commit. Si tenés GitHub configurado, opcionalmente publicá el repositorio propio desde VS Code.


