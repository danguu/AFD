%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int procesar(char *cadena); // definida en afd_func.c

%}

%union {
    char *str;
}

%token <str> CADENA

%%

input:
    /* vacío */
  | input linea
  ;

linea:
    CADENA { 
        if (procesar($1)) 
            printf("%s: ACEPTADA\n", *$1 ? $1 : "ε");
        else
            printf("%s: RECHAZADA\n", *$1 ? $1 : "ε");
        free($1);
    }
  ;

%%

