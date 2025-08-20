%{
#include <stdio.h>
#include <string.h>
#include "afd.tab.h"

extern int procesar(char *cadena);  // declaramos la función del AFD
%}

%%

[01]+   { yylval.str = strdup(yytext); return CADENA; }
ε       { yylval.str = strdup(""); return CADENA; }
\n      { /* ignorar saltos */ }
.       { /* ignorar otros */ }

%%

int yywrap(void) { return 1; }

