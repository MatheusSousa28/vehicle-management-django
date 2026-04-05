# Gestão de Manutenção de Veículos (Django)

Aplicação web completa em Django para controle pessoal de veículos e manutenções, com autenticação e isolamento de dados por usuário.

---

## Índice

- [Visão Geral](#visão-geral)
- [Funcionalidades](#funcionalidades)
- [Tecnologias](#tecnologias)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Modelo de Dados](#modelo-de-dados)
- [Requisitos](#requisitos)
- [Como Executar](#como-executar)
- [Configuração](#configuração)
- [Uso](#uso)
- [Rotas Principais](#rotas-principais)
- [Segurança e Controle de Acesso](#segurança-e-controle-de-acesso)
- [Notas de Desenvolvimento](#notas-de-desenvolvimento)
- [Ideias de Roadmap](#ideias-de-roadmap)
- [Licença](#licença)

---

## Visão Geral

Este projeto permite que usuários cadastrem veículos e registrem manutenções (preventivas ou corretivas), mantendo todas as informações restritas a cada conta autenticada.

É ideal como:

- referência prática de Django com CRUD + autenticação;
- base para evoluções em gestão de frota ou oficina;
- projeto de portfólio com foco em fundamentos full stack.

---

## Funcionalidades

- Cadastro e login de usuários.
- Dashboard com métricas do usuário:
  - total de veículos;
  - total de manutenções.
- CRUD completo de veículos.
- CRUD completo de manutenções.
- Página de detalhes da manutenção.
- Classificação de tipo de manutenção:
  - Preventiva;
  - Corretiva.
- Fluxo de logout.
- Propriedade de dados por usuário em todas as operações.

---

## Tecnologias

- **Backend:** Django 6
- **Banco de dados:** SQLite (padrão)
- **Frontend:** Templates Django + classes utilitárias de CSS
- **Auth:** Sistema de autenticação do Django
- **Linguagem:** Python 3

---

## Estrutura do Projeto

```text
vehicle-management-django/
├── controle/
│   ├── migrations/
│   ├── templates/
│   │   ├── manutencoes/
│   │   ├── veiculos/
│   │   └── registration/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manutencao_veiculos/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── db.sqlite3
└── manage.py
```

---

## Modelo de Dados

### Veículo (`Veiculo`)

- `placa`
- `marca`
- `modelo`
- `ano`
- `proprietario` (dono, vinculado a `User`)

### Manutenção (`Manutencao`)

- `veiculo` (veículo vinculado)
- `data`
- `descricao`
- `custo`
- `tipo` (Preventiva/Corretiva)

---

## Requisitos

- Python 3.10+ (recomendado: 3.12 ou 3.13)
- pip
- Ferramenta de ambiente virtual (`venv`)

---

## Como Executar

### 1) Clone o repositório

```bash
git clone https://github.com/MatheusSousa28/vehicle-management-django.git
cd vehicle-management-django
```

### 2) Crie e ative um ambiente virtual

**Linux/macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Instale as dependências

```bash
pip install -r requirements.txt
```

> Se preferir instalar manualmente, use `pip install django`.

### 4) Aplique as migrações

```bash
python manage.py migrate
```

### 5) (Opcional) Crie um usuário admin

```bash
python manage.py createsuperuser
```

### 6) Rode o servidor de desenvolvimento

```bash
python manage.py runserver
```

Abra: `http://127.0.0.1:8000`

---

## Configuração

As configurações principais estão em:

- `manutencao_veiculos/settings.py`

Padrões atuais incluem:

- banco SQLite em `db.sqlite3`;
- `DEBUG = True` (modo desenvolvimento);
- redirecionamentos de autenticação:
  - URL de login: `/accounts/login/`
  - redirecionamento pós-login: `/`
  - redirecionamento pós-logout: `/accounts/login/`

Para produção, configure pelo menos:

- `DEBUG = False`
- `SECRET_KEY` segura
- `ALLOWED_HOSTS` corretamente definido
- estratégia para arquivos estáticos/mídia
- banco de dados de produção

---

## Uso

1. Cadastre uma nova conta (`/cadastro/`) ou faça login (`/accounts/login/`).
2. Na página inicial, veja seus totais pessoais.
3. Cadastre veículos em **Veículos**.
4. Cadastre manutenções em **Manutenções**, selecionando um dos seus veículos.
5. Edite, visualize detalhes ou exclua registros quando necessário.

---

## Rotas Principais

- `/` → Dashboard inicial
- `/cadastro/` → Cadastro de usuário
- `/accounts/login/` → Login
- `/logout/` → Logout
- `/veiculos/` → Lista de veículos
- `/veiculos/cadastrar/` → Criar veículo
- `/veiculos/editar/<id>/` → Editar veículo
- `/veiculos/excluir/<id>/` → Excluir veículo
- `/manutencoes/` → Lista de manutenções
- `/manutencoes/cadastrar/` → Criar manutenção
- `/manutencoes/editar/<id>/` → Editar manutenção
- `/manutencoes/excluir/<id>/` → Excluir manutenção
- `/manutencoes/detalhe/<id>/` → Detalhe da manutenção
- `/admin/` → Admin do Django

---

## Segurança e Controle de Acesso

Esta aplicação aplica validações de propriedade para que cada usuário só possa acessar e modificar:

- seus próprios veículos;
- manutenções relacionadas aos seus veículos.

As páginas protegidas usam exigência de login e querysets filtrados em formulários/views.

---

## Notas de Desenvolvimento

- O projeto usa SQLite por padrão para simplicidade.
- A interface é renderizada no servidor com templates Django.
- Os formulários incluem customização de classes CSS para manter consistência visual.

---

## Ideias de Roadmap

- Exportar relatórios de manutenção (CSV/PDF).
- Adicionar controle de quilometragem e intervalos de serviço.
- Lembretes/notificações de manutenção.
- Dashboards de custo por período e veículo.
- Gestão de documentos do veículo.

---

## Licença

Defina a licença de sua preferência (por exemplo, MIT) e adicione um arquivo `LICENSE`.
