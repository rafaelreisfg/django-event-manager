# Event Horizon — Gestão de Eventos

Aplicação web full-stack desenvolvida em **Django** para cadastro, organização e acompanhamento de eventos, com autenticação de usuários, painel com indicadores em tempo real, busca dinâmica e interface responsiva em tema escuro.

**[Acessar aplicação ao vivo no Render](https://rafael-reis-sistema-django.onrender.com)**

---

## Sobre o projeto

O **Event Horizon** nasceu como um projeto acadêmico de desenvolvimento web com Django e foi refatorado para uma experiência completa com foco em usabilidade, segurança e visual moderno. O sistema substitui alertas nativos e rotas desprotegidas por feedback via `messages`, validações de formulário, proteção CSRF em ações críticas e uma interface própria em CSS puro (sem dependência de CDN do Bootstrap).

> **Dica de visualização:** substitua este bloco por capturas de tela da tela de login e do painel de eventos.
> ```markdown
> ![Tela de Login](docs/login.png)
> ![Painel de Eventos](docs/painel.png)
> ```

---

## Funcionalidades

### Autenticação e contas
- Cadastro de usuários com validação de campos obrigatórios, senha mínima de 6 caracteres, confirmação de senha e verificação de usuário/e-mail únicos (sem diferenciar maiúsculas de minúsculas).
- Preservação dos dados digitados em caso de erro de validação no cadastro ou login.
- Alternância para mostrar/ocultar senha nos formulários.
- Redirecionamento automático para o painel quando o usuário já está autenticado.
- Proteção de rotas com `@login_required` (`LOGIN_URL = 'index'`) e logout via formulário `POST` com token CSRF.

### Gestão de eventos (CRUD)
- **Painel resumo** com contadores de total de eventos, próximos, realizados e destaque do próximo compromisso na agenda.
- **Listagem ordenada** por data e horário com badges dinâmicos de status (`Hoje`, `Próximo`, `Realizado`).
- **Busca em tempo real** por nome ou local e **filtros por status** (`Todos`, `Próximos`, `Realizados`).
- **Cadastro e edição** de eventos com preenchimento correto de data (`YYYY-MM-DD`) e horário (`HH:MM`).
- **Exclusão segura** via requisição `POST` protegida por CSRF e modal de confirmação.
- **Feedback ao usuário** por meio do framework `messages` do Django com alertas fecháveis e estado vazio amigável.
- **Tratamento de erros** com `get_object_or_404` para IDs inexistentes.

### Interface e design
- Tema escuro (**Event Horizon**) com gradientes sutis, superfícies translúcidas, tipografia `Inter` e ícones SVG embutidos.
- Layout responsivo adaptado para desktop, tablet e celular.

---

## Tecnologias utilizadas

- **Back-end:** Python 3, Django
- **Banco de dados:** SQLite (`db_eventos.db`)
- **Front-end:** HTML5, CSS3 (`static/css/styles.css`), JavaScript vanilla
- **Produção e deploy:** Gunicorn, WhiteNoise, Render

---

## Estrutura do projeto

```text
├── apps/
│   ├── eventos/                # CRUD, formulários, views e templates de eventos
│   │   ├── templates/
│   │   │   ├── includes/       # header.html, footer.html e form.html
│   │   │   └── ...             # base_eventos, home, novo/alterar e sucesso
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   └── views.py
│   └── login/                  # Autenticação, cadastro e logo
│       ├── static/img/         # blackhole.png
│       ├── templates/          # base_login, index, novo_usuario e sucesso
│       ├── urls.py
│       └── views.py
├── config/                     # Configurações globais (settings, urls, wsgi)
├── static/css/styles.css       # Folha de estilos global
├── db_eventos.db               # Banco de dados SQLite
├── manage.py
└── requirements.txt
```

---

## Como rodar localmente

1. **Clone o repositório:**
