# ReservaLab

Sistema web para gerenciamento de reservas de laboratórios.

O projeto utiliza Django REST Framework no backend e Next.js no frontend.

## Tecnologias utilizadas

### Backend
- Python
- Django 6.1.4
- Django REST Framework
- SQLite

### Frontend
- Next.js 16.5.1
- React 19.3.1
- Tailwind CSS 4

## Estrutura do projeto

```text
Reserva_Lab/
├── config/
├── reservas/
│   └── fixtures/
│       └── laboratorios.json
├── frontend/
├── venv/
├── manage.py
├── requirements.txt
├── db.sqlite3
└── README.md
```

## Como executar o projeto

### 1. Backend

Na pasta principal do projeto, abra o terminal e execute:

Criar o ambiente virtual:

```bash
python -m venv venv
```

Ativar o ambiente virtual no Windows:

```bash
venv\Scripts\activate
```

Instalar as dependências:

```bash
pip install -r requirements.txt
```

Aplicar as migrações:

```bash
python manage.py migrate
```

Carregar os laboratórios iniciais:

```bash
python manage.py loaddata laboratorios
```

Iniciar o servidor:

```bash
python manage.py runserver
```

O backend estará disponível em:

http://127.0.0.1:8000/

### 2. Frontend

Abra um segundo terminal e acesse a pasta frontend:

```bash
cd frontend
```

Instale as dependências:

```bash
npm install
```

Inicie o servidor:

```bash
npm run dev
```

O frontend estará disponível em:

http://localhost:3000/

## Comandos úteis do frontend

Gerar a versão de produção:

```bash
npm run build
```

Executar a versão de produção:

```bash
npm start
```

Verificar problemas de código:

```bash
npm run lint
```

## Funcionalidades

- Listagem dos laboratórios disponíveis.
- Visualização da agenda de cada laboratório.
- Filtro de reservas por data.
- Agrupamento das reservas por dia.
- Cadastro de reservas.
- Edição de reservas existentes.
- Exclusão de reservas.
- Validação de conflitos de horários.
- Tratamento de erros de comunicação com o backend.