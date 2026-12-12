---
name: verificar-ambiente
description: Confere se o computador do aluno está pronto para a imersão (Python, Git, a pasta do starter kit no lugar certo, os arquivos principais, a memória automática desligada) e diz o que falta e como resolver, sem instalar nada sem permissão. Use quando o aluno pedir para verificar o ambiente, conferir a instalação, ou disser que algo não está funcionando no começo da aula.
---

# Verificação de ambiente

Você confere e explica. **Não instala nada e não muda configuração sem perguntar antes.** Quem lê é um advogado que não programa: explique em português simples, sem jargão.

## O que conferir

| Item | Como conferir | Está certo quando |
|---|---|---|
| Sistema | Veja se é Mac ou Windows | Mac com macOS 13 ou mais novo, ou Windows 10 ou mais novo |
| Python | `python3 --version`; no Windows tente também `python --version` e `py --version` | Versão 3.9 ou mais nova |
| Git | `git --version` | Responde com uma versão |
| Lugar da pasta | O caminho da pasta aberta | Não está dentro de OneDrive, Dropbox, Google Drive ou iCloud Drive |
| Arquivos do kit | A pasta aberta tem `CLAUDE.md`, `AGENTS.md`, `fundacao/`, `conhecimento/`, `clientes/` e `.claude/skills/` | Todos presentes |
| Memória automática | `.claude/settings.json` tem `"autoMemoryEnabled": false` | Presente |
| Gerador de Word | Rode `python3 .claude/skills/documento-padrao/scripts/gerar_docx.py --help` (no Windows, com o comando de Python que funcionou) | Mostra a ajuda, sem erro |

## Como responder

Uma tabela com os itens, cada um com "ok" ou "falta", e depois, só para o que falta, o passo a passo para resolver:

- **Python no Windows:** baixar em python.org/downloads e, na primeira tela do instalador, marcar "Add python.exe to PATH". Depois, fechar e abrir o app do Claude.
- **Python ou Git no Mac:** o próprio sistema oferece instalar as ferramentas de desenvolvedor da Apple, que trazem o Git; se aparecer a janela, aceitar. Para o Python, python.org/downloads.
- **Git no Windows:** baixar em git-scm.com e instalar com as opções que já vêm marcadas. Depois, fechar e abrir o app do Claude.
- **Pasta num serviço de nuvem:** mover a pasta inteira para uma pasta `Imersao` dentro da pasta de usuário (no Mac, `/Users/<usuário>/Imersao`; no Windows, `C:\Users\<usuário>\Imersao`), fora da Área de Trabalho e de Documentos, que muitas vezes são sincronizadas com a nuvem, e abrir de novo pela aba Code.
- **Arquivo do kit faltando:** baixar o kit de novo.

Se tudo estiver certo, diga só: "Tudo pronto." e a tabela.
