<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/imagenes/42_white.png">
    <source media="(prefers-color-scheme: light)" srcset="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg">
    <img alt="42 Logo" src="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg" width="80">
  </picture>
</div>

# Python Module 05 - Paquetes, Entornos y Herramientas del Alquimista

*Este proyecto ha sido creado como parte del currículo de 42 por fejimene.*

Este módulo introduce el aislamiento de entornos, la gestión de dependencias, la configuración mediante variables de entorno y la arquitectura modular de paquetes en Python. A lo largo de los ejercicios se practica cómo crear y detectar entornos virtuales (`venv`), cómo declarar e instalar librerías externas con `pip` y `Poetry`, cómo proteger credenciales con archivos `.env` y `python-dotenv`, y cómo estructurar paquetes (`__init__.py`), importaciones absolutas/relativas y dependencias circulares.

## Estructura de los Ejercicios

<table>
  <thead>
    <tr>
      <th align="center">Orden</th>
      <th align="left">Archivos</th>
      <th align="left">Conceptos Clave</th>
      <th align="left">Descripción Técnica</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="middle"><kbd>00</kbd></td>
      <td align="left"><code>ex0/construct.py</code><br><code>ex0/loading.py</code><br><code>ex0/requirements.txt</code><br><code>ex0/pyproject.toml</code></td>
      <td align="left">Entornos virtuales (<code>venv</code>) y dependencias (<code>pip</code> / <code>Poetry</code>)</td>
      <td align="left"><code>construct.py</code> detecta si la ejecución ocurre dentro de un entorno virtual, muestra las rutas de instalación e indica cómo crearlo. <code>loading.py</code> verifica las versiones de <code>pandas</code> y <code>numpy</code> declarados para <code>pip</code> y <code>Poetry</code>.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>01</kbd></td>
      <td align="left"><code>ex1/oracle.py</code><br><code>ex1/requirements.txt</code><br><code>ex1/.env.example</code><br><code>ex1/.gitignore</code></td>
      <td align="left">Variables de entorno y <code>python-dotenv</code></td>
      <td align="left">Carga la configuración (<code>MATRIX_MODE</code>, <code>DATABASE_URL</code>, <code>API_KEY</code>, <code>LOG_LEVEL</code>, <code>ZION_ENDPOINT</code>) desde un archivo <code>.env</code> o desde el entorno del sistema mediante <code>load_dotenv()</code> y <code>os.getenv()</code>, diferenciando los modos <code>development</code> y <code>production</code>.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>02</kbd></td>
      <td align="left"><code>elements.py</code><br><code>alchemy/__init__.py</code><br><code>alchemy/elements.py</code><br><code>ft_alembic_0.py</code><br><code>ft_alembic_1.py</code></td>
      <td align="left">Paquetes e interfaz pública (<code>__init__.py</code>)</td>
      <td align="left">Define el paquete <code>alchemy</code> exponiendo únicamente <code>create_air()</code> a través de <code>__init__.py</code> mientras mantiene <code>create_earth()</code> fuera de su interfaz, contrastando el acceso al módulo raíz frente al paquete.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>03</kbd></td>
      <td align="left"><code>alchemy/potions.py</code><br><code>alchemy/transmutation/</code><br><code>ft_distillation_0.py</code><br><code>ft_transmutation_0.py</code></td>
      <td align="left">Subpaquetes e importaciones absolutas y relativas</td>
      <td align="left">Combina funciones internas del paquete y del módulo raíz en <code>potions.py</code>, e implementa el subpaquete <code>alchemy/transmutation</code> donde <code>recipes.py</code> utiliza importaciones absolutas y relativas (<code>..</code>) en <code>lead_to_gold()</code>.</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>04</kbd></td>
      <td align="left"><code>alchemy/grimoire/</code><br><code>ft_kaboom_0.py</code><br><code>ft_kaboom_1.py</code></td>
      <td align="left">Dependencias circulares e importaciones diferidas</td>
      <td align="left">Contrasta dos pares de módulos con dependencia mutua: el grimorio de luz evita el ciclo mediante una importación local dentro de <code>validate_ingredients()</code>, mientras que el grimorio oscuro mantiene ambos <code>import</code> en cabecera para provocar un <code>ImportError</code>.</td>
    </tr>
  </tbody>
</table>

## Estándares y Requisitos Técnicos

El código de este módulo cumple con las especificaciones técnicas exigidas en el currículo de Python de 42:

- **Tipado estático (Type Hints):** Uso de anotaciones de tipo explícitas en funciones y colecciones (`str`, `list[str]`, `None`) validado mediante `mypy`.
- **Normativa de estilo:** Código desarrollado para Python 3.10+ conforme al estándar **PEP 8** y verificado sin advertencias mediante `flake8`.
- **Aislamiento y arquitectura:** Prohibición de modificar `sys.path`, uso de librerías externas restringido exclusivamente a los ejercicios 0 y 1, y exclusión de entornos virtuales (`.venv`) y archivos `.env` en el repositorio.

## Ejecución

Los ejercicios `ex0/` y `ex1/` son autocontenidos en sus respectivas carpetas, mientras que los paquetes y scripts de los ejercicios 2, 3 y 4 se ejecutan desde la raíz del módulo (`Python_Module_05/`):

```bash
# Opción 1: Entorno virtual tradicional con venv y pip (para ex0 y ex1)
python3 -m venv .venv
source .venv/bin/activate

# Ejercicio 0: The Sealed Laboratory (con pip y requirements.txt)
python3 ex0/construct.py
pip install -r ex0/requirements.txt
python3 ex0/loading.py

# Opción 2: Entorno gestionado con Poetry y pyproject.toml (en ex0)
cd ex0
poetry install
poetry run python construct.py
poetry run python loading.py
cd ..

# Ejercicio 1: The Oracle
pip install -r ex1/requirements.txt
cp ex1/.env.example ex1/.env
python3 ex1/oracle.py

# Ejercicio 2: The Alembic
python3 ft_alembic_0.py
python3 ft_alembic_1.py

# Ejercicio 3: Distillation and Transmutation
python3 ft_distillation_0.py
python3 ft_transmutation_0.py

# Ejercicio 4: Avoid the Explosion
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py
```

## Autor

- [Félix Jiménez](https://github.com/fexjizcas)