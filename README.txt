
================================================================================
MINIPROYECTO - ANALISIS Y DISENO DE ALGORITMOS I
Universidad del Valle
================================================================================


INTEGRANTES DEL GRUPO:

- Jose Manuel Cardona Gil - 676767
- Andres Felipe Rodríguez - 2676767
- Jorge Luis Castro S.  -  2517065

LENGUAJE UTILIZADO:
- Python 3 

-------------------------------------------------------------------------------
1. DESCRIPCION DE LOS ARCHIVOS ENTREGADOS
--------------------------------------------------------------------------------

- Informe_ADA_I.pdf      : Informe final del proyecto (planteamiento,
                            complejidades, analisis de resultados,
                            graficas y conclusiones).

- Readme.txt             : Este archivo con la descripcion del proyecto
                            e instrucciones de ejecucion.

- solucion1.py           : Implementacion de la Solucion 1 usando
                            [ESTRUCTURA 1, ej. Arreglos + Merge Sort].

- solucion2.py           : Implementacion de la Solucion 2 usando Lista Enlazada simple y
                            Arbol AVL autobalanceado implementados desde cero.

- Pruebas.py             : Script generador de instancias de prueba. verifica equivalencia
                            de salidas entre ambas soluciones, mide tiempos promedio, 
                            guarda tiempos_ejecucion.csv y genera las graficas comparativas.



- tiempos_ejecucion.csv          : Registro numerico de los tiempos medidos en ms.
- grafica_tamano_vs_tiempo.png   : Grafica comparativa en escala lineal.
- grafica_log_log.png            : Grafica comparativa en escala log-log.
- ejemplo_enunciado.txt          : Instancia del enunciado (P = 12).
- P1_pequena_inst[1-4].txt       : Instancias pequenas (P entre 13 y 54).
- P2_mediana_inst[1-4].txt       : Instancias medianas (P entre 252 y 2,840).
- P3_grande_inst[1-4].txt        : Instancias grandes (P entre 4,982 y 53,031).
- P4_enorme_inst[1-4].txt        : Instancias enormes (P entre 89,354 y 541,360).


--------------------------------------------------------------------------------

2. REQUISITOS PREVIOS

--------------------------------------------------------------------------------

- Python 3 instalado.

- solucion1.py y solucion2.py no requieren librerias externas ni metodos
  predefinidos de ordenamiento (no usan list.sort() ni sorted()).

- Para generar las graficas ejecutando medir.py primero ejecutar en la terminal:
  python -m pip install matplotlib



  --------------------------------------------------------------------------------
3. INSTRUCCIONES DE EJECUCION
--------------------------------------------------------------------------------

Abrir una terminal en la carpeta del proyecto:


a) Generar nuevamente los archivos de prueba en esta misma carpeta:
   python3 preubas.py



b) Ejecutar Solucion 1 o Solucion 2 sobre un archivo entrada.txt:
   cp ejemplo_enunciado.txt entrada.txt
   python3 solucion1.py
   python3 solucion2.py



c) Verificar equivalencia de salidas en las 17 instancias, medir tiempos y
   regenerar el CSV y las graficas:
   python3 medir.py



--------------------------------------------------------------------------------
4. FORMATO DE LOS ARCHIVOS DE ENTRADA (.txt)
--------------------------------------------------------------------------------

Linea 1            : K M Nmin Nmax
P lineas           : id;nombre;experticia;opinion

Por cada tema (K):
  1 linea          : Nombre del tema
  M lineas         : Nombre de la pregunta;id1,id2,...



