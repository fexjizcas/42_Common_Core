<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/imagenes/42_white.png">
    <source media="(prefers-color-scheme: light)" srcset="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg">
    <img alt="42 Logo" src="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg" width="80">
  </picture>
</div>

# Python Module 03 - Colecciones y Estructuras de Datos

*Este proyecto ha sido creado como parte del currículo de 42 por fejimene.*

Este módulo profundiza en el dominio de las estructuras de datos nativas de Python y en técnicas avanzadas de procesamiento en memoria (*Data Quest*). A través de un entorno de analítica de videojuegos, se trabajan las propiedades y operaciones de listas, tuplas, conjuntos y diccionarios, terminando con la generación de flujos de datos bajo demanda mediante generadores (`yield`) y la transformación eficiente de colecciones con *comprehensions*.

## Estructura de los Ejercicios

<table>
  <thead>
    <tr>
      <th align="center">Orden</th>
      <th align="left">Archivo</th>
      <th align="left">Conceptos Clave</th>
      <th align="left">Descripción Técnica</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="middle"><kbd>00</kbd></td>
      <td align="left"><code>ft_command_quest.py</code></td>
      <td align="left">Argumentos CLI y listas (<code>sys.argv</code>)</td>
      <td align="left">Recepción, conteo e iteración sobre los parámetros pasados por línea de comandos mediante el módulo <code>sys</code>.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>01</kbd></td>
      <td align="left"><code>ft_score_analytics.py</code></td>
      <td align="left">Listas dinámicas y validación</td>
      <td align="left">Almacenamiento de puntuaciones en <code>list[int]</code>, control de parámetros no numéricos y cálculo estadístico (<code>sum</code>, <code>max</code>, <code>min</code> y rango).</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>02</kbd></td>
      <td align="left"><code>ft_coordinate_system.py</code></td>
      <td align="left">Tuplas inmutables y <em>unpacking</em></td>
      <td align="left">Representación de coordenadas 3D (<code>tuple[float, float, float]</code>), desempaquetado de valores y cálculo de distancia con <code>math.sqrt()</code>.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>03</kbd></td>
      <td align="left"><code>ft_achievement_tracker.py</code></td>
      <td align="left">Conjuntos (<code>set</code>) y teoría de conjuntos</td>
      <td align="left">Gestión de logros únicos por jugador y análisis comparativo mediante operaciones de unión (<code>union</code>), intersección (<code>intersection</code>) y diferencia (<code>difference</code>).</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>04</kbd></td>
      <td align="left"><code>ft_inventory_system.py</code></td>
      <td align="left">Diccionarios (<code>dict</code>) y pares clave-valor</td>
      <td align="left">Parseo de ítems (<code>nombre:cantidad</code>), descarte de claves duplicadas, cálculo porcentual de stock y detección de elementos más y menos abundantes.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>05</kbd></td>
      <td align="left"><code>ft_data_stream.py</code></td>
      <td align="left">Generadores (<code>yield</code>) y flujos de datos</td>
      <td align="left">Implementación de generadores infinitos (<code>gen_event</code>) y consumidores iterativos (<code>consume_event</code>) tipados con <code>typing.Generator</code> para producir valores bajo demanda.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>06</kbd></td>
      <td align="left"><code>ft_data_alchemist.py</code></td>
      <td align="left"><em>List</em> y <em>Dict Comprehensions</em></td>
      <td align="left">Transformación y filtrado conciso en una sola línea de listas de jugadores y diccionarios de puntuaciones superiores a la media.</td>
    </tr>
  </tbody>
</table>

## Estándares y Requisitos Técnicos

El código de este módulo cumple con las especificaciones técnicas exigidas en el currículo de Python de 42:

* **Tipado estático (Type Hints):** Uso de anotaciones de tipo explícitas para contenedores y generadores (`list[int]`, `tuple[float, float, float]`, `set[str]`, `dict[str, int]`, `typing.Generator`) compatibles con `mypy`.
* **Normativa de estilo:** Código desarrollado para Python 3.10+ conforme al estándar **PEP 8** y validado sin advertencias mediante `flake8`.
* **Procesamiento en memoria:** Cada script incorpora el bloque `if __name__ == "__main__":` para permitir tanto su ejecución directa como su importación modular sin efectos secundarios.

## Ejecución

Cada ejercicio puede ejecutarse de forma independiente con Python 3 (incluyendo parámetros de ejemplo en los scripts que procesan argumentos por consola):

```bash
python3 ft_command_quest.py hello world 42
python3 ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ft_coordinate_system.py
python3 ft_achievement_tracker.py
python3 ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1
python3 ft_data_stream.py
python3 ft_data_alchemist.py
```

## Autor

- [Félix Jiménez](https://github.com/fexjizcas)