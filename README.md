# Python Fundamentos

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Estado](https://img.shields.io/badge/estado-en%20aprendizaje-orange)](https://github.com/jjbq-dev/python-fundamentos)

Colección de ejercicios prácticos desarrollados para aprender y reforzar los fundamentos de **Python**. Cada archivo aborda un problema concreto y permite practicar la lectura de datos desde consola, el uso de variables, las operaciones aritméticas y la presentación de resultados.

El repositorio está orientado al aprendizaje progresivo: los ejercicios son pequeños, independientes y fáciles de ejecutar y modificar.

## Contenido

| Archivo | Tema | Qué practica |
|---|---|---|
| [`ejercicio_01.py`](ejercicio_01.py) | Operaciones aritméticas | Suma, resta, multiplicación, división, división entera y residuo. |
| [`ejercicio_02.py`](ejercicio_02.py) | Conversión de temperatura | Conversión de Celsius a Fahrenheit. |
| [`ejercicio_03.py`](ejercicio_03.py) | Descuentos | Cálculo del precio final según un porcentaje de descuento. |
| [`ejercicio_04.py`](ejercicio_04.py) | Cálculo de edad | Estimación de la edad a partir del año de nacimiento. |
| [`ejercicio_05.py`](ejercicio_05.py) | División de una cuenta | Distribución del total entre varias personas, incluyendo una propina del 10 %. |

## Requisitos

- Python **3.10 o superior**.
- Git (opcional, si deseas clonar el repositorio).

No se requieren paquetes externos: los ejercicios utilizan funcionalidades incluidas en Python.

## Instalación

Clona el repositorio y accede a su directorio:

```bash
git clone https://github.com/jjbq-dev/python-fundamentos.git
cd python-fundamentos
```

Comprueba que Python esté disponible:

```bash
python --version
```

En algunos sistemas, puede ser necesario utilizar `python3` en lugar de `python`.

## Ejecución

Cada ejercicio es un script independiente. Ejecuta el archivo que quieras practicar:

```bash
python ejercicio_01.py
```

El programa solicitará los datos necesarios en la terminal y mostrará los resultados. Por ejemplo, `ejercicio_02.py` pide una temperatura en grados Celsius y calcula su equivalente en Fahrenheit.

También puedes ejecutar cualquiera de los otros archivos sustituyendo el nombre:

```bash
python ejercicio_03.py
python ejercicio_04.py
python ejercicio_05.py
```

## Consideraciones

- Ingresa valores numéricos cuando el programa los solicite.
- En los ejercicios que realizan divisiones, utiliza un divisor distinto de cero. Actualmente, los scripts no incluyen validación para todos los posibles datos incorrectos.
- `ejercicio_04.py` utiliza el año 2026 como referencia fija; actualízalo si deseas calcular la edad con otro año.

## Contribuciones

Este repositorio es un espacio de práctica y mejora continua. Si encuentras un error o quieres proponer un ejercicio:

1. Crea un fork del proyecto.
2. Abre una rama descriptiva para tu cambio.
3. Mantén cada ejercicio enfocado en un objetivo de aprendizaje.
4. Verifica su ejecución desde la terminal.
5. Envía un Pull Request explicando el cambio y su utilidad.

También puedes utilizar la sección de [Issues](https://github.com/jjbq-dev/python-fundamentos/issues) para compartir sugerencias o reportar problemas.

## Licencia

Por el momento, el repositorio no declara una licencia. Hasta que se incorpore un archivo `LICENSE`, los permisos de reutilización y distribución no están especificados.

