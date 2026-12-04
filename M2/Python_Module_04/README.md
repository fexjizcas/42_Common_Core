<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/imagenes/42_white.png">
    <source media="(prefers-color-scheme: light)" srcset="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg">
    <img alt="42 Logo" src="https://upload.wikimedia.org/wikipedia/commons/8/8d/42_Logo.svg" width="80">
  </picture>
</div>

# Python Module 04 - Manejo de Archivos y Flujos Estándar

*Este proyecto ha sido creado como parte del currículo de 42 por fejimene.*

Este módulo introduce el trabajo con archivos en Python y el uso de los canales estándar del sistema (*Cyber Archives*). A lo largo de los ejercicios se practica cómo abrir, leer y escribir archivos (`open()`), cómo controlar errores cuando un archivo no existe o no tiene permisos (`OSError`), cómo leer y escribir sin usar `input()` (`stdin`, `stdout`, `stderr`) y cómo cerrar archivos de forma segura usando `with`.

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
      <td align="left"><code>ft_ancient_text.py</code></td>
      <td align="left">Lectura de archivos (<code>open()</code>)</td>
      <td align="left">Abre el archivo recibido por argumento (<code>sys.argv</code>), lee su contenido con <code>read()</code>, lo muestra por pantalla, cierra el archivo con <code>close()</code> y captura posibles errores (<code>OSError</code>).</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>01</kbd></td>
      <td align="left"><code>ft_archive_creation.py</code></td>
      <td align="left">Escritura de archivos e <code>input()</code></td>
      <td align="left">Separa el texto por líneas con <code>splitlines()</code>, añade <code>#</code> al final de cada una y pide un nombre con <code>input()</code> para guardar el resultado en un nuevo archivo en modo escritura (<code>"w"</code>).</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>02</kbd></td>
      <td align="left"><code>ft_stream_management.py</code></td>
      <td align="left">Flujos estándar (<code>stdin</code>, <code>stdout</code>, <code>stderr</code>)</td>
      <td align="left">Sustituye <code>input()</code> por <code>sys.stdout.write()</code>, <code>sys.stdout.flush()</code> y <code>sys.stdin.readline()</code>, y envía los mensajes de error al canal de errores (<code>sys.stderr</code>).</td>
    </tr>
    <tr>
      <td align="center" valign="middle"><kbd>03</kbd></td>
      <td align="left"><code>ft_vault_security.py</code></td>
      <td align="left">Bloques <code>with</code> y manejo de errores</td>
      <td align="left">Define la función <code>secure_archive()</code> utilizando <code>with open()</code> para leer o escribir archivos asegurando que siempre se cierren automáticamente, devolviendo una tupla <code>(bool, str)</code>.</td>
    </tr>
  </tbody>
</table>

## Estándares y Requisitos Técnicos

El código de este módulo cumple con las especificaciones técnicas exigidas en el currículo de Python de 42:

- **Tipado estático (Type Hints):** Uso de anotaciones de tipo explícitas para variables de archivo y valores de retorno (`typing.IO`, `typing.TextIO`, `str`, `bool`, `tuple[bool, str]`) compatibles con `mypy`.
- **Normativa de estilo:** Código desarrollado para Python 3.10+ conforme al estándar **PEP 8** y validado sin advertencias mediante `flake8`.
- **Manejo de archivos y errores:** Control de fallos al abrir o escribir archivos (`OSError`), uso de `sys.stderr` para los errores y ejecución principal protegida con `if __name__ == "__main__":`.

## Ejecución

El archivo `ancient_fragment.txt` está en la raíz del módulo (`Python_Module_04/`) para poder usarlo desde cada carpeta (`ex0/` – `ex3/`) mediante ruta relativa sin tener que copiarlo en todas:

```bash
# Desde ex0/
python3 ft_ancient_text.py ../ancient_fragment.txt

# Desde ex1/
python3 ft_archive_creation.py ../ancient_fragment.txt

# Desde ex2/
python3 ft_stream_management.py ../ancient_fragment.txt

# Desde ex3/
python3 ft_vault_security.py
```

## Autor

- [Félix Jiménez](https://github.com/fexjizcas)