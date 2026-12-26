# Server FTP

Il progetto è una copia del video di Daniel Hirsch su YT.

Lo scopo è creare un mini server FTP in Python e usarlo per scaricare le foto dal telefono al PC senza passare dal cloud. Lui usa l'app scaricata dal playstore cx file Explorer. Dentro la tab network fa vedere l'indirizzo IP e l'indirizzo FTP

## pyenv vs uv

Daniel usa pyenv nel suo tutorial, ma su Windows non c'è il supporto ufficiale, ma solo una libreria wrapper chiamata pyenv-win. Io uso uv che ha il supporto nativo di Windows.

Senza uv, la cartella con i file d'ambiente si genera con `python3 -m venv venv` (il flag -m significa "module"). **Con uv non serve**: vedi sotto.

## uv: lezioni imparate

- uv crea e usa sempre `.venv` (col punto), non `venv`. Una `venv/` creata a mano viene ignorata → ti ritrovi con due ambienti (e magari due versioni di Python diverse). Con uv non lanciare `python -m venv`.
- La versione di Python di `.venv` la decide `.python-version` (qui 3.10.13), scaricata e gestita da uv.
- `uv add <pacchetto>` scrive in `pyproject.toml`, risolve le dipendenze, crea `uv.lock` e installa in `.venv`. **Se un passaggio fallisce, ripristina `pyproject.toml`**: se la dipendenza non compare, leggi l'errore (`uv lock` lo riproduce senza modificare nulla).
- Errore `missing field version`: `dynamic = ["version"]` non è supportato da `uv_build` → scrivere `version = "0.1.0"` a mano.
- Errore `Expected a Python module at: src\<nome>\__init__.py`: con `[build-system]` uv tratta il progetto come un pacchetto installabile e vuole la struttura `src/`. Per semplici script basta **togliere `[build-system]`**: uv gestisce solo le dipendenze.
- Aggiungere sempre `requires-python = ">=3.10"`, altrimenti uv dà un warning e lo deduce da solo.
- Eseguire gli script con `uv run backup.py` (usa `.venv` senza doverla attivare).

`pyproject.toml` minimo funzionante:

```toml
[project]
name = "ftp-backup-program"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = ["ftputil>=5.2.0"]
```

per creare un nuovo file e aprirlo con vscode la sequenza è `echo. > backup.py` seguito da `code backup.py` 

## Librerie FTP
- ftputil - [Documentazione ufficiale](https://pypi.org/project/ftputil/) e [Pip Install docs](https://pypi.org/project/ftputil/)


## Project.toml
`[build-system]`contains a `build-backend` key, which specifies the build backend to be used. 
It also contains a `requires` key, which is a list of dependencies needed to build the project
`[project]`
Most of the time, you will directly write the value of a [project] field. For example: requires-python = ">= 3.8", or version = "1.0".

However, in some cases, it is useful to let your build backend compute the metadata for you. For example: many build backends can read the version from a __version__ attribute in your code, a Git tag, or similar. In such cases, you should mark the field as dynamic using, e.g.,
```shell
[project]
dynamic = ["version"]
```
When a field is dynamic, it is the build backend’s responsibility to fill it. Consult your build backend’s documentation to learn how it does it.
If your project has dependencies, list them like this:

```shell
[project]
dependencies = [
  "httpx",
  "gidgethub[httpx]>4.0.0",
  "django>2.1; os_name != 'nt'",
  "django>2.0; os_name == 'nt'",
]
```

## Concetti di Python
### The with keyword
[w3schools docs](https://www.w3schools.com/python/ref_keyword_with.asp)
The with keyword wraps a block of code using a context manager.
It ensures setup and cleanup logic (__enter__ / __exit__) happen automatically, simplifying resource management and exception handling.

### modulo built-in sys
- `sys.argv[]`: the list of command line arguments passed to a Python script. `argv[0]` is the script name (it is operating system dependent whether this is a full pathname or not). If no script name was passed to the Python interpreter, `argv[0]` is the empty string.
- `sys.exit([arg])`
Raise a [SystemExit](https://docs.python.org/3/builtins/exceptions.html#SystemExit) exception, signaling an intention to exit the interpreter.
The optional argument arg can be an integer giving the exit status (defaulting to zero), or another type of object. If it is an integer, zero is considered “successful termination” and any nonzero value is considered “abnormal termination” by shells and the like. 
### modulo built-in os
- `os.path.isdir(path, /)`: return True if path is an existing directory. This follows symbolic links, so both islink() and isdir() can be true for the same path. 
- `os.makedirs(name, mode=0o777, exist_ok=False, *, parent_mode=None)`: Recursive directory creation function. Like mkdir(), but makes all intermediate-level directories needed to contain the leaf directory.

The mode parameter is passed to mkdir() for creating the leaf directory; see the mkdir() description for how it is interpreted. To set the file permission bits of any newly created parent directories you can set the umask before invoking makedirs(). The file permission bits of existing parent directories are not changed.

If exist_ok is False (the default), a FileExistsError is raised if the target directory already exists.

If parent_mode is not None, it is used as the mode for any newly-created, intermediate-level directories. Like mode, it is combined with the process’s umask value; see the mkdir() description. Otherwise, intermediate directories are created with the default mode, which is also subject to the umask.



## Concetti di ftputil e ftplib
### come passare la porta a `ftputil.FTPHost()`
Assume you want to connect to another than the default port, but ftplib.FTP only offers this by means of its connect method, not via its constructor. One solution is to use a custom class as a session factory:
```py
import ftplib
import ftputil

EXAMPLE_PORT = 50001

class MySession(ftplib.FTP):

    def __init__(self, host, userid, password, port):
        """Act like ftplib.FTP's constructor but connect to another port."""
        ftplib.FTP.__init__(self)
        self.connect(host, port)
        self.login(userid, password)

# Do _not_ use an _instance_ of `MySession()` as factory, -
# use the class itself.
with ftputil.FTPHost(
    host, userid, password, port=EXAMPLE_PORT, session_factory=MySession
) as ftp_host:
    # Use `ftp_host` as usual.
    ...
```

### problemi con l'indirizzo del server FTP
la libreria ftputil non vuole il prefisso `fs://` quando si estrae dal file `.env`, quindi per farlo funzionare basta scrivere l'indirizzo IP del server locale.

### how to download a file
- `download(source, target, callback=None)`: performs a download from the remote source file to a local target file. Both source and target are strings. 

```py
downloadable_img = os.getenv('SOURCE_IMG')
target_path = host.path.basename(downloadable_img)
host.download(downloadable_img, target_path)
```

download multiple files in a specified folder

```py
host.chdir(backup_from_path)
   names = host.listdir(host.curdir)
   for name in names:
        if host.path.isfile(name):  
            target = os.path.join('Camera', name)
            host.download(name, name)  
            print(name)
```