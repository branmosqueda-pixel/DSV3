# Glosario — Entorno, terminal, Git y reproducibilidad

## entornos

Un entorno aísla intérprete y dependencias. La reproducibilidad requiere fijar versiones relevantes, exportar la especificación y documentar cómo recrearla.

## rutas

Las rutas relativas se resuelven desde una raíz conocida. `pathlib.Path` evita concatenaciones frágiles y diferencias entre Windows y otros sistemas.

## terminal

La terminal permite ejecutar comandos de forma repetible. Debes distinguir directorio de trabajo, variables de entorno, código de salida y redirección.

## commits

Un commit registra un cambio lógico y su contexto. Debe ser pequeño, ejecutable y describir intención, no solo archivos modificados.

## ramas

Una rama separa una línea de trabajo. Se usa para experimentar o corregir sin comprometer la versión estable y se integra mediante revisión.

## reproducibilidad

Un resultado es reproducible cuando otra persona, con instrucciones y artefactos declarados, obtiene el mismo resultado o uno dentro de tolerancias definidas.

## Baseline

Un baseline es una solución simple y competitiva que define el mínimo que un método complejo debe superar.

## Reproducibilidad

Un resultado es reproducible cuando otra persona, con instrucciones y artefactos declarados, obtiene el mismo resultado o uno dentro de tolerancias definidas.
