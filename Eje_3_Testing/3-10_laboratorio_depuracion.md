# 3.10 — Laboratorio de depuración: la tienda bajo investigación

## Objetivos

- Reproducir fallas y registrar entradas, resultados esperados y obtenidos.
- Investigar con `print()`, breakpoints visuales y `pdb`.
- Distinguir síntoma, causa, corrección y prueba de regresión.
- Recuperar el uso de `assert` de clases anteriores.

## Video de interés

- [Técnicas de depuración (debugging) en Python](https://www.youtube.com/watch?v=XTzUluo1e2o)
- [Debugging en Python con VS Code](https://www.youtube.com/watch?v=9iZk-fxWjS4)

Los videos son complementarios. La actividad puede realizarse con las instrucciones y el código de la práctica.

## Antes de comenzar: ¿qué significa depurar?

El **testing** permite detectar y describir que existe una falla. La **depuración** busca encontrar la causa dentro del código para poder corregirla.

Depurar no es adivinar ni cambiar líneas al azar. Es seguir el recorrido del programa, observar valores y comprobar una hipótesis.

- `print()`: muestra valores que elegimos mientras el programa corre. Es simple y rápido, pero puede llenar el código de mensajes.
- **Breakpoint:** pausa la ejecución en una línea para observar qué está ocurriendo en ese momento.
- `pdb`: es el depurador interactivo incluido en Python. Permite avanzar desde la terminal y consultar variables.
- **Depurador de VS Code:** ofrece una interfaz visual para usar breakpoints, observar variables, recorrer el código y revisar la pila de llamadas.

| Herramienta | ¿Qué permite observar? | Forma de uso |
|---|---|---|
| `print()` | Valores que mostramos manualmente | Se agregan mensajes al código |
| `pdb` | Variables y recorrido del programa | Se usa desde la terminal |
| Depurador de VS Code | Variables, recorrido y pila de llamadas | Se usan breakpoints y controles visuales |

La actividad [3-9-2: Depuración de JavaScript con DevTools](3-9-2_Depuracion_JavaScript_DevTools.md) trabaja una idea parecida en el navegador. La diferencia es que DevTools depura JavaScript que se ejecuta en la página; `pdb` y VS Code depuran Python.

## El caso

Una tienda de informática recibe reclamos por cálculos incorrectos. El programa **corre**, pero no siempre respeta las reglas. Su equipo de testing debe reproducir, explicar y corregir las fallas sin modificar el código a ciegas.

### Reglas de negocio

1. Solo compra quien ingresa una contraseña correcta.
2. La cantidad de cada producto debe ser un entero positivo.
3. Ana tiene 20 % de descuento, Juan 10 % y Luis 0 %.
4. Si el **subtotal es de $50.000 o más**, se aplica un **5 % adicional sobre el precio ya descontado** (descuentos sucesivos, no se suman porcentajes).
5. Si el **subtotal es de $30.000 o más**, el envío es gratuito. En otro caso cuesta $3.000.
6. El envío se suma después de los descuentos.

## Código de partida

Abrir el archivo [`tienda_buggy.py`](practicas/tienda_buggy.py) desde VS Code. Es una versión intencionalmente defectuosa del sistema de compras.

## Expedientes: reclamos a investigar

- **Caso 1:** Ana compra 2 teclados y 1 mouse. El sistema cobra envío pese a superar $30.000 de subtotal.
- **Caso 2:** Juan compra un monitor. El total no coincide con el descuento sucesivo anunciado.
- **Caso 3:** El sistema acepta un carrito con cero unidades de un producto.
- **Caso 4:** Un subtotal exactamente de $50.000 no recibe el 5 % adicional.

> Para el caso 4, podés agregar temporalmente al diccionario `PRODUCTOS` un artículo de prueba de precio `50000`, o usar un carrito con dos auriculares y otro artículo de prueba de $6.000. No hace falta cambiar la lógica para crear datos de prueba.

## A. Reproducir y observar con `print()`

Antes de corregir, registrar cada caso:

| Caso | Entrada | Esperado | Obtenido | Hipótesis |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

Insertar `print()` en funciones estratégicas para observar `subtotal`, `porcentaje`, `total` y `envio`. Identificar al menos **dos causas** y justificar con valores observados.

## B. Depuración visual con VS Code

1. Abrir `tienda_buggy.py` en VS Code.
2. Colocar un breakpoint en `procesar_compra()` antes de `calcular_envio(total)`.
3. Iniciar depuración con **F5** (seleccionar **Python File**, si se solicita).
4. Observar variables y comparar `subtotal` con `total`.
5. Usar **F10** (Step Over), **F11** (Step Into) y **Shift+F11** (Step Out).
6. Investigar el caso 2: entrar en `aplicar_descuento()` y observar cómo cambia `porcentaje`.

**Consigna:** no corregir hasta poder señalar una línea concreta y explicar por qué contradice una regla.

## C. Depuración con `pdb`

Insertar temporalmente `breakpoint()` dentro de `aplicar_descuento()`. Ejecutar desde terminal con `python tienda_buggy.py` (o `py tienda_buggy.py` en Windows).

| Comando | Uso |
|---|---|
| `n` | Ejecutar la siguiente línea |
| `s` | Entrar en una función |
| `p subtotal` | Mostrar el valor de `subtotal` |
| `p porcentaje` | Mostrar el porcentaje |
| `c` | Continuar |
| `q` | Salir |

Comparar con `print()` y el depurador gráfico. Quitar `breakpoint()` antes de entregar.

## D. Corregir y probar

**Resultados esperados, según las reglas:**

| Prueba | Resultado esperado |
|---|---|
| Ana: 2 teclados + 1 mouse | Total $30.400; envío $0 |
| Juan: 1 monitor | Total $81.225; envío $0 |
| Luis: 1 mouse | Total $11.000; envío $3.000 |
| Clave incorrecta | `{"error": "Acceso denegado"}` |
| Cantidad 0 | `ValueError` |
| Luis: artículo de prueba de $50.000 | Total $47.500; envío $0 |

**Desafío extra:** escribir tres `assert` y una prueba que compruebe que cantidad cero genera `ValueError`.

```python
resultado = procesar_compra("ana", "1234", {"teclado": 2, "mouse": 1})
assert resultado["total"] == 30400
```

## Cierre

- ¿En qué se diferencia **detectar** un error de **depurarlo**?
- ¿Qué ventaja tiene reproducir el error antes de tocar el código?
- ¿Cuál herramienta resultó más útil y por qué?

