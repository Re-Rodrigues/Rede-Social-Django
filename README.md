# Rede Social

Aplicação de rede social desenvolvida com Django. Usuários podem criar uma conta,
publicar posts com imagens, comentar e editar seus perfis.

## Requisitos

- Python 3.10 ou superior
- pip

## Instalação local (Windows PowerShell)

Na raiz do repositório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python sga\manage.py migrate
python sga\manage.py runserver
```

A aplicação fica disponível em <http://127.0.0.1:8000/>.

Para encerrar o servidor, use `Ctrl+C`. O banco SQLite e as imagens enviadas
ficam em `sga/` e não são versionados.

## Configuração

O modo de desenvolvimento usa valores locais padrão. Para configurar o ambiente
no PowerShell:

```powershell
$env:DJANGO_DEBUG = "true"
$env:DJANGO_SECRET_KEY = "uma-chave-local"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

Gere uma chave para um ambiente próprio com:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Em ambientes publicados, defina `DJANGO_DEBUG=false`, uma `DJANGO_SECRET_KEY`
privada e os domínios em `DJANGO_ALLOWED_HOSTS`. Não reutilize a chave de
desenvolvimento. O servidor `runserver` e o SQLite são destinados ao
desenvolvimento; uma implantação pública também precisa de servidor WSGI/ASGI,
HTTPS, banco de dados e configuração de arquivos estáticos adequados.

## Comandos úteis

```powershell
python sga\manage.py check
python sga\manage.py test
```

## Stack

- Python e Django
- SQLite
- Templates Django, CSS e HTML
- Pillow para imagens
