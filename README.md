# Python Fundamentos

Cinco ejercicios cortos para practicar las bases de **Python**: entrada de datos por consola, variables, operaciones aritméticas y formato de resultados. Cada script es independiente, así que puedes ejecutarlos y modificarlos en cualquier orden.

## Contenido

| Archivo | Qué hace |
|---|---|
| [`ejercicio_01.py`](ejercicio_01.py) | Suma, resta, multiplica y divide dos números; muestra división entera y residuo |
| [`ejercicio_02.py`](ejercicio_02.py) | Convierte grados Celsius a Fahrenheit |
| [`ejercicio_03.py`](ejercicio_03.py) | Calcula el precio final tras un descuento |
| [`ejercicio_04.py`](ejercicio_04.py) | Calcula la edad que cumples este año |
| [`ejercicio_05.py`](ejercicio_05.py) | Divide una cuenta entre varias personas, con 10 % de propina |

## Instalación

Necesitas Python 3.6 o superior (por el uso de *f-strings*, cadenas que insertan variables). No hay dependencias externas.

```bash
git clone https://github.com/jjbq-dev/python-fundamentos.git
cd python-fundamentos
python --version
```

En algunos sistemas el comando es `python3`.

## Ejemplos de uso

Dividir una cuenta de 100 entre 4 personas:

```console
$ python ejercicio_05.py
Ingrese el valor total de la cuenta: 100
Ingrese el numero de personas para dividir la cuenta: 4
El valor total de la cuenta es de 110.00 e incluye una propina del 10% y cada persona debe pagar 27.50
```

Convertir una temperatura:

```console
$ python ejercicio_02.py
Ingrese la temperatura en grados Celsius: 25
25.00 grados Celsius son equivalentes a 77.00 grados Fahrenheit.
```

## Limitaciones conocidas

Los scripts no validan los datos ingresados:

- Escribe solo números y usa punto para los decimales.
- En `ejercicio_01.py`, el segundo número no puede ser cero.
- En `ejercicio_05.py`, el número de personas debe ser un entero mayor que cero.

## Cómo contribuir

Las correcciones y los ejercicios nuevos son bienvenidos.

1. Haz un *fork* del repositorio.
2. Crea una rama: `git checkout -b mejora/validar-entradas`.
3. Mantén cada ejercicio enfocado en un solo objetivo y sigue la numeración `ejercicio_NN.py`.
4. Ejecuta el script para comprobar que funciona.
5. Abre un *Pull Request* que explique qué cambiaste y por qué.

Sé respetuoso y concreto al revisar el trabajo de otras personas.

## Licencia

Este repositorio aún no declara una licencia. Que el código sea público no concede por sí solo permiso para reutilizarlo o distribuirlo.

---

**¿Quieres practicar y aportar?** Un buen primer cambio es validar la división por cero. [Abre un *issue*](https://github.com/jjbq-dev/python-fundamentos/issues) con tu propuesta.