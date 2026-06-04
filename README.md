# Cadastro de Clientes

Sistema web local para cadastrar e gerenciar clientes, com automação para importar dados diretamente de planilhas Excel.

## O que faz

- Formulário web para cadastrar clientes (nome, e-mail, telefone, CPF/CNPJ)
- Tabela com todos os clientes salvos, com opção de remover
- Bot de automação que lê uma planilha `.xlsx` e preenche o formulário automaticamente, cliente por cliente, até acabar

## Tecnologias

- **Python 3** + **Flask** — servidor web local
- **SQLite** — banco de dados local (sem instalação)
- **Selenium** + **webdriver-manager** — automação do navegador
- **openpyxl** — leitura de planilhas Excel

## Requisitos

- Python 3.10 ou superior
- Google Chrome instalado

## Instalação

```bash
# Clone o repositório
git clone https://github.com/Gaveta-cmd/cliente-app.git
cd cliente-app

# Crie o ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

## Como usar

### 1. Iniciar o servidor

```bash
python app.py
```

Acesse **http://localhost:5000** no navegador. O site já está pronto para uso.

---

### 2. Cadastro manual

Preencha o formulário no site e clique em **Salvar cliente**. O cliente aparece na tabela na mesma página.

---

### 3. Importar clientes via planilha Excel

**Formato da planilha** — a primeira linha deve ser o cabeçalho com essas colunas (nomes em minúsculo):

| nome | email | telefone | cpf_cnpj |
|------|-------|----------|----------|
| Maria Silva | maria@email.com | (11) 91234-5678 | 123.456.789-00 |
| João Pereira | joao@email.com | (21) 99876-5432 | 987.654.321-00 |

> Para gerar uma planilha de exemplo já formatada, execute:
> ```bash
> python criar_excel_exemplo.py
> ```

**Rodar o bot** (com o servidor já rodando em outro terminal):

```bash
python bot.py sua_planilha.xlsx
```

O bot abre o Chrome automaticamente, preenche e salva cada cliente da planilha, e exibe o progresso no terminal:

```
Lendo planilha: clientes.xlsx
  10 registro(s) encontrado(s)

Abrindo Chrome...

Iniciando preenchimento...

  [1/10] Maria Silva — salvo
  [2/10] João Pereira — salvo
  ...
  [10/10] Carlos Lima — salvo

----------------------------------------
Concluído: 10/10 registros salvos
```

## Estrutura do projeto

```
cliente-app/
├── app.py                  # Servidor Flask + API REST
├── bot.py                  # Bot de preenchimento automático
├── criar_excel_exemplo.py  # Gera planilha de exemplo
├── requirements.txt        # Dependências Python
├── clientes_exemplo.xlsx   # Planilha de exemplo
└── templates/
    └── index.html          # Interface web
```

## Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Página principal |
| GET | `/api/clientes` | Lista todos os clientes |
| POST | `/api/clientes` | Cadastra novo cliente |
| DELETE | `/api/clientes/<id>` | Remove um cliente |
