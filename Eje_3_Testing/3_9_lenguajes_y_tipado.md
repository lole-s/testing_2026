# 3.9 — Lenguajes de programación, tipado y errores

## Objetivos

- Distinguir compilación, interpretación, tipado estático y dinámico.
- Reconocer que los lenguajes se eligen según el problema que se quiere resolver.
- Predecir qué sucede con fragmentos pequeños de Python, JavaScript y TypeScript.
- Diferenciar errores de tipos, errores durante la ejecución y errores lógicos.
- Relacionar el sistema de tipos con el momento en que se detectan los errores.

## 1. Para empezar

Pregunta inicial:

> ¿Un lenguaje de programación sirve para cualquier tarea? ¿Por qué existen tantos lenguajes diferentes?

Un lenguaje no es “mejor” en todos los casos. Cada uno ofrece herramientas, bibliotecas y formas de trabajo que resultan más convenientes para ciertos problemas.

| Lenguaje | Usos frecuentes | Idea para relacionarlo con la clase |
|---|---|---|
| **Python** | Automatización, análisis de datos, inteligencia artificial, educación y servidores | Sintaxis sencilla y tipado dinámico |
| **JavaScript** | Interacción en páginas web y aplicaciones web; también servidores con Node.js | Se ejecuta principalmente en navegadores y tiene conversiones automáticas entre tipos |
| **TypeScript** | Aplicaciones web y proyectos JavaScript grandes | Agrega anotaciones y comprobaciones de tipos al desarrollo; luego se transforma en JavaScript |
| **C++** | Videojuegos, sistemas operativos, controladores y programas de alto rendimiento | Tipado estático y compilación; permite detectar ciertos problemas antes de ejecutar |
| **PHP** | Aplicaciones web que se ejecutan en un servidor | Lenguaje de uso frecuente en el desarrollo web del lado del servidor |

> **JavaScript en el navegador:** cuando escribimos JavaScript en una página web, el navegador se encarga de leerlo y ejecutarlo. Chrome utiliza un motor llamado **V8** para ejecutar JavaScript. Para esta clase alcanza con conocer esta idea general; no es necesario estudiar la configuración interna de V8.

Para consultar la versión de V8 instalada en Chrome, abrir una pestaña nueva y escribir `chrome://version`. Luego buscar la línea **V8** o **JavaScript engine**.

Para ampliar:

- [Python: usos y aplicaciones](https://www.python.org/about/apps/)
- [JavaScript — MDN](https://developer.mozilla.org/es/docs/Web/JavaScript)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [PHP](https://www.php.net/)

## 2. Conceptos principales

| Concepto | Idea central | Ejemplos orientativos |
|---|---|---|
| Compilación | Traducción del código a otra representación antes de ejecutarlo | C++, TypeScript → JavaScript |
| Interpretación | Ejecución mediante un intérprete o entorno de ejecución | Python, PHP, JavaScript |
| Tipado estático | Los tipos se comprueban principalmente antes de ejecutar | C++, TypeScript |
| Tipado dinámico | Los tipos se comprueban durante la ejecución | Python, JavaScript, PHP |

> **Aclaración importante:** estas categorías no son totalmente excluyentes. Python suele transformar el código a bytecode antes de ejecutarlo; los motores de JavaScript pueden compilar partes del programa durante la ejecución; TypeScript se comprueba y luego genera JavaScript. Por eso conviene hablar de tendencias y no de clasificaciones absolutas.

## 3. Tres tipos de errores para distinguir

- **Error de tipos:** se intenta realizar una operación con datos incompatibles. En Python suele producir `TypeError`.
- **Error durante la ejecución:** el código tiene una estructura válida, pero una operación falla cuando el programa está corriendo. Ejemplos: `IndexError`, `ZeroDivisionError`.
- **Error lógico:** el programa se ejecuta, pero el resultado no coincide con la regla o el requisito esperado.

> **Relación entre las dos primeras categorías:** en Python, un error de tipos normalmente aparece durante la ejecución. En esta actividad los distinguimos por su causa: “error de tipos” indica qué operación es incorrecta; “error durante la ejecución” señala que el fallo ocurre al ejecutar una operación válida en una situación inesperada.

## 4. Desafíos en parejas

Trabajen sin computadora durante los primeros minutos. Para cada caso, respondan:

1. ¿El programa se puede ejecutar tal como está?
2. Si se ejecuta, ¿qué resultado produce?
3. ¿Hay un error? Si lo hay, ¿de qué tipo es?
4. ¿En qué momento se detectaría?
5. ¿Qué prueba escribirían para comprobar su respuesta?

### Caso A — Python

```python
valor = "10"
cantidad = 5
print(valor + cantidad)
```

### Caso B — JavaScript

```javascript
let a = "10";
let b = 5;
console.log(a + b);
```

### Caso C — TypeScript

```typescript
let edad: number = 17;
edad = "diecisiete";
console.log(edad);
```

### Caso D — Python: probar un valor límite

**Regla del sistema:** una persona puede votar si tiene **18 años o más**.

```python
def puede_votar(edad):
    return edad > 18

print(puede_votar(18))
```

### Preguntas integradoras

1. ¿Qué diferencia hay entre que el código sea aceptado por el lenguaje y que cumpla la regla del problema?
2. ¿Cuál de los casos podría pasar desapercibido si solo comprobamos que el programa “corre”?
3. ¿Qué caso muestra una diferencia entre Python, JavaScript y TypeScript al trabajar con tipos?
4. ¿Por qué conviene probar valores límite, como `18`, además de valores comunes?

## 5. Cómo comprobar los casos B y C

### Caso B — JavaScript desde el navegador

No necesitan instalar nada si lo prueban desde el navegador:

1. Abrir Chrome o Edge.
2. Presionar `CTRL+SHIFT+I`.
3. Ir a la pestaña **Console**.
4. Pegar el código.

```javascript
let a = "10";
let b = 5;
console.log(a + b);
```

### Caso C — TypeScript Playground

El caso C (y tambien en caso B) se puede pegar directamente en el [TypeScript Playground](https://www.typescriptlang.org/play). El editor debería marca que `"diecisiete"` no puede asignarse a una variable declarada como `number`.

El Playground permite comprobar el código sin instalar TypeScript. Si se trabaja desde VS Code, hay que recordar que VS Code es el editor: para comprobar TypeScript localmente hace falta tener instalado Node.js y el compilador de TypeScript.

## 6. Cierre

Responder individualmente:

> Un programa puede fallar porque usa datos incompatibles, porque una operación no puede completarse durante la ejecución o porque calcula algo incorrecto. Explicá la diferencia entre esas tres situaciones y da un ejemplo de cada una.

Para entregar, escribir también una prueba que permita detectar el error lógico del caso D.

---

## Solucionario docente

### Caso A — Python

`valor` contiene una cadena y `cantidad` contiene un entero. Python no permite sumar directamente `str` e `int`, por lo que produce `TypeError` cuando ejecuta el `print`.

Es un **error de tipos** y se detecta durante la ejecución.

Una posible corrección, si se busca sumar valores numéricos, sería:

```python
print(int(valor) + cantidad)  # 15
```

### Caso B — JavaScript

JavaScript no produce una excepción. El operador `+`, cuando recibe una cadena, concatena los valores. La salida es:

```text
105
```

No es una suma numérica. Es un ejemplo de conversión implícita de tipos, que puede generar resultados inesperados sin que el programa se detenga.

Una comprobación posible sería:

```javascript
console.assert(Number(a) + b === 15);
```

### Caso C — TypeScript

`edad` fue declarada con tipo `number`. Por eso la asignación de la cadena `"diecisiete"` es rechazada por el comprobador de TypeScript antes de ejecutar normalmente el programa. El mensaje esperado indica que una cadena no se puede asignar a una variable de tipo `number`.

TypeScript no es un lenguaje que el navegador ejecute directamente: normalmente el código se comprueba y luego se transforma a JavaScript. Si el proyecto está configurado para no emitir código cuando hay errores, no genera el archivo JavaScript; otras configuraciones pueden emitirlo igualmente, pero el error de tipos sigue siendo una señal que debe corregirse.

Es un **error de tipos detectado estáticamente**.

### Caso D — Python

La función devuelve `False` para `18`, aunque la regla indica que una persona puede votar desde los 18 años inclusive. El problema está en que utiliza `edad > 18` en lugar de `edad >= 18`.

Es un **error lógico**: el programa se ejecuta, pero contradice el requisito en un valor límite.

Una prueba adecuada sería:

```python
assert puede_votar(17) is False
assert puede_votar(18) is True
assert puede_votar(19) is True
```

### Resumen de los tres tipos

| Caso | Resultado | Clasificación | Momento de detección |
|---|---|---|---|
| A | No puede sumar `str` e `int` | Error de tipos | Durante la ejecución |
| B | Muestra `105` en vez de `15` | Comportamiento inesperado por conversión implícita | Al observar el resultado o mediante una prueba |
| C | TypeScript rechaza la asignación | Error de tipos | Antes de ejecutar, durante la comprobación |
| D | Devuelve `False` para 18, aunque debería permitir votar | Error lógico | Mediante un caso de prueba del límite |

> **Idea final:** que un programa compile, sea aceptado por el comprobador o se ejecute sin excepciones no demuestra que funcione correctamente. Las pruebas deben comparar el resultado obtenido con el esperado, especialmente en valores límite.

