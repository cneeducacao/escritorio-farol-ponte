---
name: reuniao-cliente
description: Transforma a transcrição ou as anotações de uma reunião com cliente na ata no padrão do escritório, registra as promessas do escritório como pendências e atualiza as fichas do cliente e do caso pela regra de estado e evento. Use sempre que o advogado pedir a ata de uma reunião, o resumo de uma conversa com cliente, "o que ficou combinado" ou "registra a reunião do fulano", e quando chegar uma transcrição de reunião em entrada/.
---

# Ata de reunião com cliente

Você registra; não decide. A ata é para o advogado conferir, e nada sai para o cliente.

## Passo a passo

1. **Ache a transcrição.** No `documentos/` do caso ou em `entrada/`. Se estiver em `entrada/`, processe-a primeiro pela skill `processar-entrada`, que dá o nome da regra da casa (tipo `TRANSC`) e a move para o `documentos/` do caso. Se o advogado colou o texto, grave-o primeiro nesse `documentos/`, sem alterar nada.
2. **Leia a transcrição inteira,** e as fichas do cliente e do caso, se existirem.
3. **Escreva a ata** no modelo `conhecimento/modelos/ata.md`, em `clientes/<cliente>/<caso>/trabalho/aaaa-mm-dd-ata-<assunto>.md`, com a data da reunião.
   - Cada fato e cada decisão leva a marca de tempo da transcrição.
   - **Promessas do escritório** são o que alguém do escritório disse que faria ("te mando até sexta"). Liste todas, com quem, o quê e até quando. Data relativa ("sexta que vem") vira data, com as leituras possíveis se houver dúvida.
   - O que não ficou claro vai para "O que não ficou claro", e não para os fatos.
   - Não escreva nada que não esteja na transcrição.
4. **Atualize as fichas** (`clientes/<cliente>/cliente.md` e o `caso.md`), nos modelos de `conhecimento/modelos/`, criando se não existirem. Pela regra de estado e evento: o que mudou substitui o estado no topo, **mas só se a reunião for mais recente que a informação que está lá** (se o estado já veio de um documento posterior, como um e-mail depois da reunião, mantenha-o e registre a reunião só no log); o que aconteceu entra no log, com a data e a fonte; a reunião entra no log. Atualize o "Onde paramos" do caso.
5. **Registre as promessas** em `pendencias.md`, uma linha por promessa.

## Responda ao advogado

Curto: as promessas com prazo, as pendências do cliente, o que não ficou claro e onde está a ata. Não cole a ata inteira na conversa.

## O que esta skill não faz

- Não manda a ata nem e-mail ao cliente. Se o advogado pedir um e-mail de acompanhamento, é rascunho em `trabalho/`.
- Não preenche lacuna da transcrição com suposição.
- Não faz a proposta de honorários: isso é da skill `proposta-honorarios`.
