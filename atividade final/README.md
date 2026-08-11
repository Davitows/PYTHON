# Painel de Controle de Tarefas (Flask)

Projeto completo desenvolvido conforme os requisitos do exercício "Praticando" (páginas 40-41).

## Recursos implementados

1. Gerenciamento de rotas e templates (Jinja2 + template `base.html`)
2. Banco de dados SQLite (`database.db`), tabelas `usuarios` e `tarefas`
3. Autenticação de usuários (registro, login, logout, senha com hash `werkzeug.security`, proteção de rotas via `session`)
4. CRUD completo de tarefas (`/dashboard`, `/nova_tarefa`, `/editar/<id>`, `/excluir/<id>`)
5. Integração com API externa (frase motivacional via https://api.adviceslip.com/advice)
6. Interface com Bootstrap 5 + ícones Bootstrap Icons, responsiva
7. Segurança: `SECRET_KEY` configurada, `DEBUG=False`, senha em hash
8. Filtro de tarefas por status via dropdown, sem recarregar a página (rota `/api/tarefas/filtro` retornando JSON) + cores dos cards por status (amarelo/azul/verde)
9. Modo escuro com persistência em `localStorage`
10. Página `/progresso` com gráficos de barras e pizza (Chart.js), dados vindos de `/api/progresso` (JSON)

### Desafio avançado — API REST
Rotas em `/api/tarefas` (GET, POST, PUT `/api/tarefas/<id>`, DELETE `/api/tarefas/<id>`) que retornam/recebem JSON, permitindo atualizar a lista via `fetch()` sem recarregar a página.

## Como rodar no VS Code

1. Abra a pasta `painel_tarefas` no VS Code.
2. Crie um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Linux/Mac
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Rode a aplicação:
   ```bash
   python app.py
   ```
5. Acesse no navegador: **http://127.0.0.1:5000**

O banco `database.db` é criado automaticamente na primeira execução (função `init_db()`).

## Estrutura de pastas

```
painel_tarefas/
├── app.py
├── requirements.txt
├── database.db          (criado automaticamente)
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── registro.html
│   ├── dashboard.html
│   ├── form_tarefa.html
│   └── progresso.html
└── static/
    ├── css/style.css
    └── js/modo_escuro.js
```

## Fluxo de uso

1. Acesse `/registro` e crie uma conta.
2. Faça login em `/login`.
3. No `/dashboard`, crie, edite, filtre e exclua suas tarefas.
4. Use o botão "Modo Escuro" no menu para alternar o tema (fica salvo).
5. Acesse "Progresso" para ver os gráficos de tarefas por status.
