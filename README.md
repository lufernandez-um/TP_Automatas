# Tp integrador automatas

## A tener en cuenta

Para aprobar el examen final de la materia deberán presentar un proyecto. Dicho proyecto consistirá en desarrollar una aplicación, que permita, sobre un archivo con formato csv que incluye registros de tráfico de conexiones de wifi de varios usuarios y con distintos dispositivos a una red wifi, encontrar información útil.  
Aclaración: para Input_Octects y Ouput_Octects la unidad de medida es byte, para Session_Time, la unidad de medida es segundos.

El trabajo deberá cumplir con las siguientes pautas

- Ser realizado en grupo de hasta 4 alumnos como máximo.
- Incluir el nombre de los integrantes del grupo.
- Incluir explicación del proyecto: cuál es la información que se obtiene y su utilidad.
- Explicación individual de la aplicación desarrollada.
- Ser implementado mediante Python y utilizando las herramientas y conocimientos visto en la materia.
- Utilizar expresiones regulares y el módulo re de Python.
- Guardar los registros leídos del archivo con formato csv (que incluye registros de tráfico de conexiones de wifi de varios usuarios y con distintos dispositivos a una red wifi), en una lista o diccionario de Python.
- Guardar sólo los registros válidos, es decir, que tengan todos los valores de los campos correctos (uso de expresiones regulares) y no vacíos, en caso de no ser así, descartar el registro con error, al final mostrar cuales son los registros que tienen errores y se descartaron.
- Identificar los campos relevantes a mostrar según la aplicación a realizar.
- Incluir las listas que se requieran para filtrar la información (usuarios, etc.).
- Mostrar la información en la interfaz desarrollada y exportar a Excel.

## Consigna

Ejercicio 6:
Seguimiento del tráfico de AP (Access point), para determinar cuál es el
AP, que más tráfico (Input Octects + Output Octects) ha tenido en un período
de tiempo (rango de fechas). Debe incluir la posibilidad de ingresar un
rango de fechas.

### Dudas durante el desarrollo

- ***Para agrupar los datos ¿Usamos IP o MAC?***

### Explicacion del proyecto

  La informacion que obtenemos con el proyecto es el uso de los acces point
  en un escenario real en un rango de tiempo determinado. Esto puede ser muy
  util para administradores de red que necesitan saber la carga real de la red
  para poder tomar mejores deciciones en cuanto a invertir en más equipos o como
  distribuir los que ya existen. Ademas como filtramos los campos que tienen errores
  puede servir para encontrar fallos recurrentes que esten teniendo los AP.
