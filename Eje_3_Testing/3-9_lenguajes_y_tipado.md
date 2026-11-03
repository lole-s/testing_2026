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

### Videos de interés

- [Tipos de lenguajes de programación](https://www.youtube.com/watch?v=gFMMmi-EYEM)
- [Compilador e intérprete](https://www.youtube.com/watch?v=H46Z2aIVvqk)
- [Tipado estático y tipado dinámico](https://www.youtube.com/watch?v=M32Az-IRUQI)
- [Historia de JavaScript](https://www.youtube.com/watch?v=ZGB_hQiI4ac)

No es necesario ver todos los videos durante la clase. La explicación y los ejemplos permiten trabajar sin conexión.

### Lenguajes y usos frecuentes

| Lenguaje | ¿Compilado o interpretado? | ¿Tipado dinámico o estático? | Usos frecuentes |
|---|---|---|---|
| **Python** | Interpretado en su uso habitual; primero puede convertirse a bytecode | Dinámico | Automatización, análisis de datos, inteligencia artificial, educación y servidores |
| **JavaScript** | Interpretado por el navegador o por NodeJS del lado el Servidor | Dinámico | Interacción en páginas web, aplicaciones web y servidores con Node.js |
| **TypeScript** | Transformado a JavaScript | Estático | Aplicaciones web y proyectos JavaScript grandes |
| **C++** | Compilado | Estático | Videojuegos, sistemas operativos, controladores y programas de alto rendimiento |
| **PHP** | Interpretado por el servidor | Dinámico | Aplicaciones web que se ejecutan en un servidor |

La tabla es una comparación introductoria. En la práctica, los motores y las herramientas combinan interpretación, compilación y optimizaciones.

> **JavaScript en el navegador:** cuando escribimos JavaScript en una página web, el navegador se encarga de leerlo y ejecutarlo. Chrome utiliza un motor llamado **V8** para ejecutar JavaScript. Para esta clase alcanza con conocer esta idea general; no es necesario estudiar la configuración interna de V8.

Para consultar la versión de V8 instalada en Chrome, abrir una pestaña nueva y escribir `chrome://version`. Luego buscar la línea **V8** o **JavaScript engine**.

Para continuar con la depuración en el navegador, realizar la [actividad puente 3-9-2: Depuración de JavaScript con DevTools](3-9-2_Depuracion_JavaScript_DevTools.md).

Para ampliar:

- [Python: usos y aplicaciones](https://www.python.org/about/apps/)
- [JavaScript — MDN](https://developer.mozilla.org/es/docs/Web/JavaScript)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [V8](https://v8.dev/)
- [PHP](https://www.php.net/)

## 2. Conceptos principales

| Concepto | Idea central | Ejemplos orientativos |
|---|---|---|
| Compilación | Traducción del código a otra representación antes de ejecutarlo | C++ |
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

El caso C (y también el caso B) se puede pegar directamente en el [TypeScript Playground](https://www.typescriptlang.org/play). El editor debería marcar que `"diecisiete"` no puede asignarse a una variable declarada como `number`.

El Playground permite comprobar el código sin instalar TypeScript. Si se trabaja desde VS Code, hay que recordar que VS Code es el editor: para comprobar TypeScript localmente hace falta tener instalado Node.js y el compilador de TypeScript.

## 6. Cierre

Responder individualmente:

> Un programa puede fallar porque usa datos incompatibles, porque una operación no puede completarse durante la ejecución o porque calcula algo incorrecto. Explicá la diferencia entre esas tres situaciones y da un ejemplo de cada una.

Para entregar, escribir también una prueba que permita detectar el error lógico del caso D.

---


