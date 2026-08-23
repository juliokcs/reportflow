# Roteiro de demonstração do ReportFlow

## Objetivo

Demonstrar que o ReportFlow já possui uma base funcional para validar, agendar, enviar e registrar relatórios em PDF.

A demonstração não representa a versão final instalada na empresa.

## Preparação

Antes da reunião:

```powershell
git status --short --branch
python -m unittest discover -s tests -v
```

Confirmar:

- Git sem alterações pendentes.
- Todos os testes passando.
- PDFs fictícios disponíveis.
- `.env` configurado somente para teste.
- Nenhuma credencial visível.
- Destinatário de teste conferido.
- Banco com dados exclusivamente demonstrativos.

## Mensagem de abertura

O ReportFlow automatiza a etapa que começa quando o relatório em PDF está disponível. Ele valida o arquivo, respeita uma configuração de horário, envia por e-mail e registra o resultado.

O protótipo utiliza Gmail e arquivos locais apenas para validar o conceito. A integração definitiva será adaptada ao ambiente da empresa.

## Demonstração da API

Iniciar:

```powershell
python -m uvicorn app.main:app --reload
```

### 1. Status

Abrir:

```text
http://127.0.0.1:8000/status
```

Explicar que essa rota confirma que a aplicação está online.

### 2. Relatórios

Abrir:

```text
http://127.0.0.1:8000/reports
```

Mostrar:

- identificador;
- nome;
- arquivo;
- disponibilidade;
- frequência;
- dia;
- horário.

Explicar que essas configurações poderão ser armazenadas fora do código em uma versão futura.

### 3. Histórico

Abrir:

```text
http://127.0.0.1:8000/history
```

Mostrar:

- relatório;
- data e hora;
- sucesso ou erro;
- mensagem de erro.

Explicar que o próximo passo será evitar duplicidades e permitir filtros.

### 4. Documentação automática

Abrir:

```text
http://127.0.0.1:8000/docs
```

Explicar que a API poderá ser integrada a um painel ou outros sistemas.

## Demonstração dos testes

No terminal:

```powershell
python -m unittest discover -s tests -v
```

Explicar que os testes simulam:

- PDF inexistente;
- PDF vazio;
- extensão incorreta;
- envio bem-sucedido;
- falha no servidor de e-mail;
- registro no banco;
- consulta ao banco;
- agendamentos diário e semanal.

Os testes não enviam e-mails reais.

## Envio real opcional

Somente realizar se:

- o destinatário estiver confirmado;
- a conta de teste estiver correta;
- o cliente concordar;
- não houver dados confidenciais.

Não executar o scheduler sem revisar os horários.

## Perguntas esperadas

### O sistema já integra com Power BI?

Ainda não. Primeiro precisamos confirmar licenças, permissões e o método atual de exportação.

### Funciona com Outlook?

A arquitetura permite substituir o Gmail por SMTP corporativo ou Microsoft Graph, mas a escolha depende do ambiente do cliente.

### Pode enviar relatórios mensais?

Está planejado. A regra precisa definir o dia, horário, feriados e prevenção de duplicidade.

### Precisa ficar aberto?

O protótipo precisa. Na instalação empresarial ele será configurado como processo permanente.

### Pode atender outras empresas?

Sim. O produto está sendo estruturado para ser reutilizável, mas configurações e isolamento por cliente pertencem a uma fase posterior.

## Encerramento

O objetivo da próxima fase é transformar o MVP demonstrado em um piloto adaptado ao ambiente real da empresa.

Essa fase depende do levantamento de:

- origem dos PDFs;
- provedor de e-mail;
- infraestrutura;
- destinatários;
- horários;
- aprovação;
- primeiro relatório piloto.