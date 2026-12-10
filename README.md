# ReportFlow

Automação do agendamento, envio e controle de relatórios corporativos em PDF.

## Visão geral

O ReportFlow foi criado para reduzir o trabalho manual envolvido na distribuição recorrente de relatórios empresariais.

Fluxo pretendido:

```text
Power BI / Excel
        ↓
Exportação para PDF
        ↓
ReportFlow
        ↓
Validação
        ↓
Agendamento
        ↓
Envio por e-mail
        ↓
Histórico
```

A primeira versão trabalha com PDFs já disponíveis em uma pasta. A geração automática a partir de Power BI ou Excel será definida após o levantamento técnico no ambiente do cliente.

## Estado atual

```text
Projeto encerrado
MVP desenvolvido para um cliente que não seguiu adiante
Não preparado para produção
```

O ReportFlow foi construído como MVP de demonstração para uma empresa interessada em automatizar o envio de relatórios. O levantamento técnico foi preparado (ver `docs/CLIENT_DISCOVERY.md`), mas o projeto não foi contratado, e o desenvolvimento foi encerrado nesta versão.

## Funcionalidades implementadas

- Descoberta de arquivos PDF.
- Validação básica de PDFs.
- Configuração de múltiplos relatórios.
- Envio por e-mail com anexo.
- Agendamento diário.
- Agendamento semanal.
- Histórico de sucesso e erro em SQLite.
- Consulta de relatórios pela API.
- Consulta de histórico pela API.
- PDFs fictícios para demonstração.
- Testes automatizados sem envio de e-mails reais.

## Tecnologias

- Python
- FastAPI
- Uvicorn
- Schedule
- SQLite
- SMTP
- Unittest
- Git e GitHub

O ReportLab é utilizado somente em desenvolvimento para criar PDFs fictícios.

## Estrutura

```text
reportflow/
├── app/
│   ├── database.py
│   ├── email_service.py
│   ├── main.py
│   ├── report_config.py
│   ├── report_manager.py
│   ├── report_service.py
│   └── scheduler.py
├── docs/
│   ├── CLIENT_DISCOVERY.md
│   └── DEMO.md
├── reports/
│   ├── carga.pdf
│   ├── teste.pdf
│   └── vendas.pdf
├── tests/
├── tools/
│   └── create_sample_reports.py
├── .env.example
├── requirements.txt
└── requirements-dev.txt
```

## Configuração local

### 1. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 2. Ativar no PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

Para executar o sistema:

```powershell
python -m pip install -r requirements.txt
```

Para desenvolvimento:

```powershell
python -m pip install -r requirements-dev.txt
```

### 4. Configurar o ambiente

Copie `.env.example` para `.env` e preencha localmente:

```env
EMAIL_USER=
EMAIL_PASSWORD=
TEST_RECIPIENT=
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
```

`SMTP_HOST` e `SMTP_PORT` permitem usar outro provedor de e-mail (por exemplo, `smtp.office365.com`) sem alterar o código.

Nunca envie `.env` ou credenciais ao Git.

### 5. Inicializar o banco

```powershell
python -m app.database
```

## Executar a API

```powershell
python -m uvicorn app.main:app --reload
```

Endereços:

- API: `http://127.0.0.1:8000`
- Documentação: `http://127.0.0.1:8000/docs`
- Relatórios: `http://127.0.0.1:8000/reports`
- Histórico: `http://127.0.0.1:8000/history`
- Status: `http://127.0.0.1:8000/status`

## Executar os testes

```powershell
python -m unittest discover -s tests -v
```

Os testes utilizam mocks e bancos temporários. Eles não enviam e-mails e não alteram o banco local.

## Executar o scheduler

```powershell
python -m app.scheduler
```

Atenção: o scheduler utiliza as configurações reais do `.env` e pode enviar e-mails quando o horário configurado chegar.

Para encerrar:

```text
Ctrl + C
```

## Rotas da API

| Método | Rota | Finalidade |
|---|---|---|
| GET | `/` | Mensagem inicial |
| GET | `/status` | Estado da aplicação |
| GET | `/about` | Informações do produto |
| GET | `/reports` | Relatórios configurados e disponibilidade |
| GET | `/history` | Histórico de envios |

## Limitações atuais

- O servidor SMTP é configurável, mas só foi testado com Gmail.
- O destinatário ainda é único.
- Configurações estão escritas em Python.
- Frequência mensal ainda não foi implementada.
- Não existe prevenção de duplicidade.
- O scheduler depende de um processo aberto.
- A API não possui autenticação.
- O histórico não possui paginação.
- Não há integração real com Power BI ou Excel.
- Não há integração com Microsoft 365.
- Não há painel administrativo.
- O sistema ainda não foi instalado no ambiente empresarial.

## Próximas etapas após o levantamento

- Confirmar o primeiro relatório piloto.
- Definir como os PDFs serão produzidos.
- Identificar a pasta ou sistema de origem.
- Definir o provedor de e-mail corporativo.
- Confirmar destinatários e horários.
- Definir aprovação humana.
- Implementar prevenção de duplicidade.
- Definir a regra mensal.
- Instalar o sistema como processo permanente.
- Adicionar logs, alertas e novas tentativas.
- Preparar homologação e treinamento.

## Segurança

- Credenciais ficam somente no `.env`.
- `.env`, banco local e ambiente virtual são ignorados pelo Git.
- PDFs de demonstração não contêm dados reais.
- O repositório não deve conter senhas, tokens ou informações confidenciais.

## Documentação complementar

- [Roteiro da demonstração](docs/DEMO.md)
- [Levantamento com o cliente](docs/CLIENT_DISCOVERY.md)