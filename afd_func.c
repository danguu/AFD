#include <string.h>

int procesar(char *cadena) {
    char estado = 'A'; // q0 = A, q1 = B, q2 = C
    for(int i=0; cadena[i]; i++){
        char c = cadena[i];
        switch(estado){
            case 'A':
                if(c=='0') estado='B';
                else estado='A';
                break;
            case 'B':
                if(c=='0') estado='B';
                else estado='C';
                break;
            case 'C':
                if(c=='0') estado='B';
                else estado='A';
                break;
        }
    }
    return (estado=='C'); // solo q2 = C es final
}

