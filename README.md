# PROJETO_JARVIS (IA)

Estrutura inicial do **Jarvis** (assistente de IA) para rodar localmente via terminal.

## Rodar agora (sem dependências)

```powershell
python .\main.py
```

## Rodar no Telegram

1) Crie um bot no BotFather e pegue o token.

2) No PowerShell, defina o token e rode:

```powershell
$env:TELEGRAM_BOT_TOKEN='SEU_TOKEN_AQUI'
python .\telegram_bot.py
```

## Deploy no Railway (para rodar 24/7)

1) Suba este projeto para um repositório Git (ex.: GitHub).

2) No Railway:
- New Project -> Deploy from GitHub (selecione o repo)
- Em Variables, adicione `TELEGRAM_BOT_TOKEN` (ou `BOT_TOKEN`) com o token do BotFather

3) (Recomendado) Para não perder suas tarefas:
- Crie um Volume e monte em um caminho (ex.: `/data`)
- O Jarvis detecta `RAILWAY_VOLUME_MOUNT_PATH` automaticamente e salva `jarvis_tasks.json` nesse volume

O start command já está configurado no `railway.json` como `python telegram_bot.py`.

## Comandos v1 (tarefas)

No prompt do Jarvis:

- `criar tarefa Comprar cafe` (ou `adicionar ...`, `nova ...`)
- `listar tarefas`
- `listar pendentes`
- `listar concluidas`
- `concluir 3`
- `reabrir 3`
- `editar 3 Comprar cafe (mercado)`
- `detalhe 3`
- `buscar cafe`
- `lembrar 3 as 13:00 hoje`
- `me lembra da reuniao as 13:00 hoje`
- `quem sou eu`
- `me chama de Thalisson`
- `prioridade 3 alta`
- `tag 3 sap logistica`
- `listar #sap`
- `planejar 3 amanha`
- `sub add 3 ligar pro fornecedor`
- `sub ok 3 1`
- `adiar 3 10m`
- `silenciar 3`
- `exportar` (envia backup .json no Telegram)
- (importar) envie um arquivo `jarvis_backup_*.json` no chat do bot
- `limpar concluidas`
- `remover 3`
- `hoje`
- `sair`

Os dados ficam salvos em `jarvis_tasks.json` na raiz do projeto.

## Próximos passos (me diga o que você quer)

- **Interface**: terminal, web (Streamlit) ou voz?
- **Modelo**: API (OpenAI/Outro) ou modelo local?
- **Ferramentas**: acessar arquivos, planilhas, web, WhatsApp, e-mail?
