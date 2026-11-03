# 3-9-2 — Misión: desbloquear el laboratorio con DevTools

**Duración sugerida:** 40 minutos.

Esta actividad conecta la clase sobre lenguajes y tipado con el laboratorio posterior de depuración en Python. La propuesta es una pequeña misión interactiva: primero se juega, luego se investiga por qué una combinación válida no desbloquea el panel.

## Objetivos

- Diferenciar observar un resultado incorrecto de investigar su causa.
- Usar la consola y la pestaña **Sources** de Chrome DevTools.
- Colocar un breakpoint y observar variables durante la ejecución.
- Seguir el estado de una aplicación: ronda, respuesta y puntaje.
- Relacionar un breakpoint de JavaScript con `breakpoint()` de Python y el depurador de VS Code.

## Antes de comenzar

JavaScript se ejecuta en el navegador. Chrome utiliza el motor V8 para ejecutar JavaScript. DevTools está incorporado al navegador; no hace falta instalar un programa adicional.

Recurso de referencia: [Depurar JavaScript con Chrome DevTools](https://developer.chrome.com/docs/devtools/javascript).

## La misión

El laboratorio tiene un panel bloqueado. Para desbloquearlo hay que resolver tres pruebas.

- Cada respuesta correcta suma **10 puntos**.
- Una respuesta incorrecta suma **0 puntos**.
- Con **20 puntos o más**, el panel debería desbloquearse.

Abrir [`3-9-2_devtools.html`](practicas/3-9-2_devtools.html) en Chrome y probar el juego antes de leer el código.

## A. Jugar y registrar lo que ocurre

1. Resolver las tres pruebas usando los botones.
2. Probar una combinación con dos respuestas correctas y una incorrecta.
3. Registrar las respuestas elegidas y el mensaje final.
4. Comparar el resultado obtenido con la regla de la misión.

Completar:

| Respuestas | Puntaje esperado | Mensaje esperado | Resultado obtenido |
|---|---:|---|---|
| Dos correctas y una incorrecta | 20 | Panel desbloqueado | |

Preguntas iniciales:

- ¿El programa se detiene con una excepción?
- ¿El puntaje llega a 20?
- Si llega a 20, ¿por qué podría no desbloquearse el panel?

## B. Investigar con la consola

1. Abrir DevTools con `F12` o `Ctrl+Shift+I`.
2. Revisar la pestaña **Console**.
3. Ejecutar `puntaje` y `ronda` después de completar la misión.
4. Observar qué valores tienen las variables al terminar.

Si la consola no permite acceder a las variables, usar la pestaña **Sources** y colocar un breakpoint dentro de `responder()`. Las variables locales se observan mientras la función está pausada.

## C. Seguir el recorrido con un breakpoint

1. Abrir la pestaña **Sources**.
2. Buscar el archivo `3-9-2_devtools.html`.
3. Colocar un breakpoint en la línea que evalúa si el puntaje alcanza para desbloquear el panel.
4. Volver a iniciar la misión y elegir dos respuestas correctas y una incorrecta.
5. Avanzar con **Step over**.
6. Observar `puntaje`, `ronda` y la condición que decide el mensaje final.

Preguntas:

- ¿Qué valor tiene `puntaje` cuando termina la tercera ronda?
- ¿La regla pide `20` o un valor mayor que `20`?
- ¿Qué diferencia hay entre `>` y `>=` en este caso?
- ¿Qué información aportó el breakpoint que no mostraba solamente el mensaje de la página?

## D. Corregir y probar

Encontrar la condición defectuosa y corregirla para que el panel se desbloquee con 20 puntos o más.

Después de corregirla, probar al menos estas combinaciones:

| Respuestas | Puntaje | Resultado esperado |
|---|---:|---|
| Tres correctas | 30 | Panel desbloqueado |
| Dos correctas y una incorrecta | 20 | Panel desbloqueado |
| Una correcta y dos incorrectas | 10 | Panel bloqueado |

## Cierre

Responder individualmente:

> ¿Qué diferencia hay entre jugar una aplicación para descubrir que algo falla y depurarla para encontrar la línea que causa el problema?

Relacionar la experiencia con Python:

- `console.log()` se parece a `print()`.
- Un breakpoint de DevTools se parece a `breakpoint()`.
- La pestaña **Sources** permite recorrer JavaScript de una manera parecida al depurador visual de VS Code.
