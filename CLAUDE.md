@AGENTS.md

# Para o Claude Code

O `AGENTS.md`, importado acima, é o manual da pasta e vale para qualquer IA. Este arquivo acrescenta o que é do Claude Code. Os subagentes também leem este arquivo: o que está aqui vale para eles.

## Procedimentos prontos

Os procedimentos do escritório são skills, em `.claude/skills/`. Quando o pedido combinar com uma delas, use a skill em vez de improvisar. As regras de conteúdo (preço, playbook, redação) ficam na base, e a skill aponta para lá.

## Quando delegar

Esta seção é para a conversa principal, que orquestra.

- **Só delegue quando o advogado pedir,** ou quando a tarefa for ler mais de 20 documentos.
- Todo pedido de delegação diz: o objetivo, os arquivos a ler, o que devolver e o que conta como pronto.
- O que um subagente devolve é relato, não prova: confira antes de afirmar ao advogado.
- Decisão nunca se delega.

## Contas

Toda conta (horas, valores, prazos, percentuais) é feita rodando código, nunca de cabeça, e a memória de cálculo vai junto.
