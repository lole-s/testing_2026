# Cierre práctico — Eje 2: Mi PC como cliente y servidor

**Modalidad:** individual · **Tiempo:** 30–40 minutos

## 1. Identificar tu equipo
Abrí CMD y ejecutá:
```cmd
ipconfig /all
ping 127.0.0.1
nslookup example.com
```
Anotá la IPv4, MAC y puerta de enlace del adaptador conectado. ¿Qué nombre consultaste con nslookup? ¿Qué dirección devolvió? Si no responde, registrá el error.

## 2. Levantar un servidor
Creá una carpeta nueva y abrila en VS Code. Dentro creá index.html:
```html
<h1>Mi servidor funciona</h1>
<p>Testing 2026</p>
```
En la terminal ejecutá `python -m http.server 8000 --bind 127.0.0.1` (si python no funciona, probá con py). Dejá la terminal abierta.

En el navegador ingresá http://127.0.0.1:8000. Observá también el registro en la terminal. Identificá protocolo, IP y puerto. ¿Qué programa es el cliente y cuál el servidor?

## 3. Diagnosticar una falla
Probá http://127.0.0.1:8001. Si no hay ningún servicio escuchando en ese puerto, el navegador debe informar que no se puede establecer la conexión. Si el puerto estuviera ocupado por otro servicio, la respuesta podría corresponder a ese otro servicio; en ese caso, usá otro puerto libre distinto de 8000 para la prueba. ¿Qué sucede? Volvé a la URL correcta. Detené el servidor con Ctrl+C y recargá la página con Ctrl+F5. ¿Qué sucede ahora? Explicá por qué un ping exitoso no garantiza que HTTP funcione.

## 4. Entrega
En una hoja o archivo registrá los datos del punto 1, las dos URL, los resultados y un dibujo sencillo navegador → servidor → navegador. Aclaración: ambos programas están en la misma PC; el tráfico local no necesita salir al router. Mostrá al docente el funcionamiento antes de detener el servidor.

