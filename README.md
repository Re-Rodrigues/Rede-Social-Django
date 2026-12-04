<div align="center">

# Rede Social

**Conecte-se. Compartilhe. Descubra.**

Aplicação web full-stack de rede social desenvolvida com Python e Django.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)

[![Acessar aplicação](https://img.shields.io/badge/ACESSAR_APLICAÇÃO-0F766E?style=for-the-badge&logo=googlechrome&logoColor=white)](https://rede-social-django.onrender.com)

[Sobre o projeto](#sobre-o-projeto) • [Funcionalidades](#funcionalidades) • [Como executar](#executando-localmente) • [Deploy](#deploy-no-render)

</div>

---

## Demonstração online

**[rede-social-django.onrender.com](https://rede-social-django.onrender.com)**

Crie uma conta e explore o feed, as publicações e os perfis diretamente pelo navegador.

> A aplicação utiliza o plano gratuito do Render. O primeiro acesso após um período de inatividade pode demorar cerca de um minuto. Os dados e uploads da demonstração são temporários.

---

## Sobre o projeto

**Rede Social** é uma aplicação web full-stack desenvolvida com Python e Django, que permite aos usuários compartilhar publicações, interagir por meio de comentários e personalizar seus perfis.

O projeto explora conceitos de desenvolvimento web, autenticação, modelagem de dados, persistência de informações e construção de interfaces responsivas, com uma identidade visual minimalista no estilo Clean Premium.

## Funcionalidades

- Cadastro, login e logout de usuários;
- Feed de publicações;
- Criação de publicações com título, descrição e imagem opcional;
- Visualização individual de publicações e comentários;
- Perfis personalizados com foto, biografia e informações pessoais;
- Edição do próprio perfil;
- Denúncia de perfis com registro do motivo;
- Painel administrativo do Django;
- Interface responsiva e mensagens de feedback.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Django 5.2 LTS | Backend, autenticação, rotas e ORM |
| SQLite | Persistência de dados local |
| Django Templates | Renderização das páginas no servidor |
| HTML5 e CSS3 | Estrutura, identidade visual e responsividade |
| Pillow | Suporte ao processamento de imagens |

## Interface

A identidade visual utiliza tons neutros, azul-petróleo, componentes reutilizáveis e espaçamentos consistentes. O feed possui navegação lateral, área de publicações e painel complementar, adaptados para diferentes tamanhos de tela.

## Arquitetura

A aplicação segue o padrão MVT (Model–View–Template) do Django, separando os modelos de dados, a lógica das requisições e a apresentação da interface.

```text
Rede-Social-Django/
├── sga/
│   ├── aplic/
│   │   ├── migrations/
│   │   ├── static/css/
│   │   ├── templates/
│   │   ├── admin.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── signals.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── sga/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   └── manage.py
├── requirements.txt
└── README.md
```

## Executando localmente

### Pré-requisitos

- Python 3.10 ou superior, compatível com as dependências do projeto
- pip e Git

### Instalação (Windows PowerShell)

```powershell
git clone https://github.com/Re-Rodrigues/Rede-Social-Django.git
cd Rede-Social-Django
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python sga/manage.py migrate
python sga/manage.py runserver
```

Acesse [http://127.0.0.1:8000/](http://127.0.0.1:8000/) no navegador.

### Painel administrativo

```powershell
python sga/manage.py createsuperuser
```

Acesse [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

As variáveis podem ser exportadas no terminal ou configuradas no ambiente. O Django não
lê `.env` automaticamente nesta implementação.

```powershell
$env:DJANGO_DEBUG="true"
$env:DEMO_LOCAL_MEDIA="true"
python sga/manage.py runserver
```

## Autor

**Renan Rodrigues da Silva**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Re-Rodrigues)

---
Projeto desenvolvido para estudo e aprimoramento de conhecimentos em desenvolvimento web full-stack.
