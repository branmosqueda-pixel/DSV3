# Glosario — Python profesional para datos

## funciones

Una función encapsula una transformación con entradas, salida y efectos laterales explícitos. Las funciones pequeñas son más fáciles de probar y reutilizar.

## módulos

Un módulo agrupa código relacionado y define una interfaz importable. Evita copiar funciones entre notebooks.

## excepciones

Las excepciones representan fallos que deben propagarse, transformarse o registrarse conscientemente; ocultarlas con `except: pass` destruye evidencia.

## tipos

Los tipos describen la forma esperada de los datos. Las anotaciones no sustituyen validación en ejecución, pero reducen ambigüedad y mejoran herramientas.

## logging

El logging registra eventos con nivel, hora y contexto. A diferencia de `print`, permite filtrar, redirigir y auditar una ejecución.

## pruebas

Una prueba automatizada expresa un comportamiento esperado. Debe ser determinista, rápida y fallar por una causa comprensible.

## Baseline

Un baseline es una solución simple y competitiva que define el mínimo que un método complejo debe superar.

## Reproducibilidad

Un resultado es reproducible cuando otra persona, con instrucciones y artefactos declarados, obtiene el mismo resultado o uno dentro de tolerancias definidas.
