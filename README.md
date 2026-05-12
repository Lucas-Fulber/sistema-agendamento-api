# 📅 Sistema de Agendamento de Serviços (Backend)

## 📌 Descrição

API backend desenvolvida com fins academicos utilizando Django e Django REST Framework para gerenciamento de agendamentos de serviços.

O sistema permite que **prestadores** cadastrem serviços e horários disponíveis, enquanto **clientes** podem visualizar e realizar agendamentos.

---

## 🚀 Tecnologias utilizadas

* Python
* Django
* Django REST Framework
* SQLite
* JWT (SimpleJWT)

---

## 👥 Tipos de usuário

### 👤 Cliente

* Visualiza serviços disponíveis
* Cria agendamentos
* Cancela apenas agendamentos pendentes

### 👷 Prestador

* Cadastra serviços
* Define disponibilidade
* Gerencia agendamentos recebidos

## 🔐 Autenticação

* Sistema baseado em JWT
* Login retorna token de acesso
* Rotas protegidas por autenticação

## ⚙️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd agendamento_api
```

---

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

---

### 3. Ativar ambiente

#### Windows

```bash
.venv\Scripts\activate
```

---

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 5. Rodar migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 6. Iniciar servidor

```bash
python manage.py runserver
```

---

## 🔗 Endpoints principais

### 👤 Usuários

#### Registro

```http
POST /api/users/register/
```

#### Login

```http
POST /api/users/login/
```

#### Usuário logado

```http
GET /api/users/me/
```

---

### 🛠️ Serviços

#### Listar (público)

```http
GET /api/services/
```

#### Criar (prestador)

```http
POST /api/services/
```

---

### 📅 Disponibilidade

#### Criar disponibilidade (prestador)

```http
POST /api/scheduling/availabilities/
```

---

### 📌 Agendamentos

#### Cliente cria agendamento

```http
POST /api/scheduling/appointments/client/
```

#### Cliente lista seus agendamentos

```http
GET /api/scheduling/appointments/client/
```

#### Prestador lista agendamentos recebidos

```http
GET /api/scheduling/appointments/provider/
```

#### Prestador confirma/cancela

```http
PATCH /api/scheduling/appointments/provider/<id>/status/
```

#### Cliente cancela agendamento

```http
PATCH /api/scheduling/appointments/client/<id>/cancel/
```

## 🧪 Testes 

A API pode ser testada utilizando:

* Postman - (recomenda-se a utilização de Postman, o qual foi utilizado durante fase de desenvolvimento)
* Insomnia
* curl

---

## 📁 Estrutura do projeto

```
agendamento_api/
│ manage.py
│ requirements.txt
│ .env.example
│ README.md
│
├── config/
├── users/
├── services/
├── scheduling/
```

---

## 👨‍💻 Autor

Lucas Fulber - Estudante de analise e desenvolvimento de sistemas
Linkedin: https://www.linkedin.com/in/lucasfulber/
GitHub: https://github.com/Lucas-Fulber