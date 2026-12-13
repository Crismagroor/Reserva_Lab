# ReservaLab

Sistema web para gerenciamento de reservas de laboratórios.

O projeto utiliza Django REST Framework no backend e Next.js no frontend.

## Tecnologias utilizadas

### Backend
- Python
- Django
- Django REST Framework
- SQLite

### Frontend
- Next.js 16.5.1
- React 19.3.1
- Tailwind CSS 4

## Estrutura do projeto

```text
Reserva_Lab/
├── backend/
│   ├── config/
│   ├── reservas/
│   │   └── fixtures/
│   │       └── laboratorios.json
│   ├── manage.py
│   └── requirements.txt
├── frontend/
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Backend

Na pasta principal do projeto, abra o terminal.

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```bash
venv\Scripts\activate
```

Acesse a pasta backend:

```bash
cd backend
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Aplique as migrações:

```bash
python manage.py migrate
```

Crie um superusuário para acessar o painel administrativo:

```bash
python manage.py createsuperuser
```

Siga as instruções do terminal para definir o usuário e a senha.

Carregue os laboratórios iniciais:

```bash
python manage.py loaddata laboratorios
```

Inicie o servidor:

```bash
python manage.py runserver
```

O backend estará disponível em:

http://127.0.0.1:8000/

O painel administrativo estará disponível em:

http://127.0.0.1:8000/admin/

### 2. Frontend

Abra um segundo terminal na pasta principal do projeto e acesse:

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

## Funcionalidades

- Listagem dos laboratórios disponíveis.
- Visualização da agenda de cada laboratório.
- Filtro de reservas por data.
- Agrupamento das reservas por dia.
- Cadastro de reservas.
- Edição de reservas existentes.
- Exclusão de reservas.
- Validação de conflitos de horários.
- Validação do horário de funcionamento dos laboratórios (07h30 às 22h30).
- Validação de datas e horários.
- Tratamento de erros de comunicação com o backend.

## Testes automatizados

O backend possui testes automatizados utilizando o Django REST Framework.

Para executar os testes:

```bash
cd backend
python manage.py test reservas
```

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