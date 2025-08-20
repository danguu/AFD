# AFD

````markdown
# Proyecto: Autómata Finito Determinista (AFD)

Este proyecto implementa un AFD (Autómata Finito Determinista) en dos versiones:

-Python: lectura de configuración desde un archivo `.txt` y evaluación de cadenas.
-C con Flex y Bison: implementación simple del mismo AFD directamente en código (el que acepta cadenas binarias que terminan en `01`).

## Archivos

### Versión en Python
- `afd.py` → programa principal en Python.
- `config.txt` → archivo de configuración del AFD.
- `cadenas.txt` → archivo con cadenas de prueba.

### Versión en C (Flex/Bison)
- `afd.l` → especificación de Flex (lectura de cadenas).
- `afd.y` → gramática mínima de Bison.
- `afd_func.c` → lógica del AFD (transiciones y aceptación).
- `main.c` → punto de entrada del programa.

## Cómo ejecutar

### Python
````
1. Crear el archivo `config.txt` con el AFD:
````  
   states: q0,q1,q2
   alphabet: 0,1
   start: q0
   accept: q2
   transitions:
   q0,0->q1
   q0,1->q0
   q1,0->q1
   q1,1->q2
   q2,0->q1
   q2,1->q0
````

2. Crear el archivo `cadenas.txt`:

   ```txt
   01
   101
   111
   100
   ε
   0101
   010
   ```

3. Ejecutar:

   ```bash
   python3 afd.py config.txt cadenas.txt
   ```
### C con Flex y Bison

1. Generar los archivos intermedios y compilar:

   ```bash
   bison -d afd.y
   flex afd.l
   gcc afd.tab.c lex.yy.c afd_func.c main.c -o afd -lfl
   ```

2. Ejecutar con el archivo `cadenas.txt`:

   ```bash
   ./afd < cadenas.txt
   ```
## Ejemplo de salida

Para el AFD que acepta cadenas binarias que **terminan en `01`**, la salida es:

```
01: ACEPTADA
101: ACEPTADA
111: RECHAZADA
100: RECHAZADA
ε: RECHAZADA
0101: ACEPTADA
010: RECHAZADA
```
