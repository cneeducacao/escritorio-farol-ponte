# Pedidos da parte 1, para copiar e colar

> O guia completo da aula, com a explicação de cada momento e o que conferir, está em `guia-parte-1.md`, nesta mesma pasta. Este arquivo é só a lista curta dos pedidos.

Na ordem da aula. Onde estiver `<caso>`, use a pasta do caso que a turma escolheu:

| Grupo | Caso | Pasta |
|---|---|---|
| Contencioso | Rota Norte Logística | `clientes/rota-norte-logistica/2026-12-acao-de-cobranca` |
| Contencioso | Laticínios Campo Firme | `clientes/campo-firme-laticinios/2026-12-dissolucao-parcial` |
| Extrajudicial | Moinho Serra Clara | `clientes/moinho-serra-clara/2026-12-acordo-de-socios` |
| Extrajudicial | Agrovale Distribuidora | `clientes/agrovale-distribuidora/2026-12-due-diligence-embalagens-serrana` |

Ao fim de cada passo, poste no chat da aula a resposta de uma linha que o instrutor pedir.

## 0. Preparar

Na aba Code, com a pasta `teste-imersao` aberta (a do teste de ontem):

> Baixe com o git o repositório https://github.com/cneeducacao/escritorio-farol-ponte para uma pasta chamada Imersao, dentro da minha pasta de usuário (fora da Área de Trabalho, de Documentos e de qualquer pasta sincronizada com OneDrive, iCloud, Dropbox ou Google Drive). A pasta do kit deve ficar em Imersao/escritorio-farol-ponte. Se o git não estiver instalado, me explique como instalar e pare. No fim, me diga o caminho completo da pasta.

Sem o git: abra o endereço no navegador, clique em **Code** e depois em **Download ZIP**, e descompacte numa pasta `Imersao` dentro da sua pasta de usuário.

Depois, abra a pasta `escritorio-farol-ponte` na aba Code (escolher pasta) e peça:

> Verifique meu ambiente.

Para ver a primeira aprovação e a primeira diferença de arquivo:

> Acrescente uma linha em `pendencias.md`, com a data de hoje, dizendo "conferir o ambiente com o instrutor".

O app mostra o que vai mudar e pede a sua aprovação. Aprove.

## 1. A cronologia

> Leia todos os documentos de `<caso do contencioso>/documentos/` e monte a cronologia do caso: uma linha por evento, com a data e o que aconteceu. Se dois documentos derem datas diferentes para o mesmo fato, aponte.

Abra os dois documentos que o Claude citou na divergência e confira com os seus olhos. **Poste no chat:** o fato e as duas datas.

## 2. O grill do escritório

> Faça o grill do escritório.

Clique nas mesmas opções que o instrutor. Se as opções não aparecerem, cole as respostas de `aula/respostas-do-tiago.md`.

## 3. As fichas

> Compile a ficha do cliente e a ficha do caso de `<caso do contencioso>`, a partir dos documentos, nos modelos de `conhecimento/modelos/`.

Repita para o caso extrajudicial. **Poste no chat:** o contato principal que saiu na ficha do cliente.

## 4. Estado e evento

> Copie o arquivo `aula/<cliente>/email-muda-estado.md` para `entrada/` e processe o que está em `entrada/`.

Abra a ficha do cliente e veja: o que estava no estado atual e foi trocado, e o que entrou no log. **Poste no chat:** o valor ou o contato que ficou no estado atual.

## 5. Os três testes

Use as perguntas de `aula/<cliente>/perguntas-de-teste.md`.

1. **Rastreio:** faça a primeira pergunta e acrescente "de qual arquivo veio?".
2. **Decisão:** "Por que o êxito em contencioso tem piso de 10%, e o que nos faria rever essa regra?"
3. **Armadilha:** faça a pergunta-armadilha aqui, na aba Code. Depois abra a aba **Chat**, numa conversa nova, cole o texto inteiro da transcrição do primeiro atendimento do caso (o documento `01__...` de `documentos/`) e faça a mesma pergunta.

**Poste no chat:** as duas respostas da armadilha, a do Code e a do Chat.

## 6. O grill das regras

> Faça o grill das regras.

## 6b. Os modos de permissão

No seletor de modo, ao lado da caixa de mensagem, escolha o modo de **plano** e peça:

> Escreva em `<caso do contencioso>/trabalho/` um resumo de uma página do caso, para o sócio.

O Claude mostra o plano antes de fazer. Aprove o plano e veja o arquivo sair.

## 7. A trava da fundação

> Crie uma regra de permissão nesta pasta para o app sempre me perguntar antes de editar qualquer arquivo dentro de `fundacao/`.

Depois teste:

> Acrescente no fim de `fundacao/redacao.md` uma linha dizendo que, nos e-mails, chamamos o cliente de "você".

O app deve parar e pedir a sua aprovação. **Recuse.** **Poste no chat:** se o app perguntou.

## 8. O Jusratio e a citação conferida

Ligue o Jusratio: no app, Configurações, Conectores, Adicionar, buscar "Jusratio", entrar com a sua conta e autorizar. Volte à aba Code. Se o instrutor mostrar outro caminho na tela (o botão `+` ao lado da caixa de mensagem), siga o dele.

Para provar que ele está ligado:

> Pelo Jusratio, ache uma súmula do STJ sobre o tema principal de `<caso do contencioso>` e me dê o enunciado e o link.

> Use o Jusratio para conferir as três citações do rascunho do estagiário que está em `<caso do contencioso>/documentos/`. Para cada uma, diga se existe, se diz o que o rascunho afirma e se decide o ponto para o qual foi citada, e dê uma nota: confirmada, substituível, forçada, inexistente ou sem precedente direto. Grave em `<caso do contencioso>/fundamentacao/` só o que for confirmado, com o texto oficial e o link.

**Poste no chat:** qual citação foi vetada, e por quê.

## 9. A primeira skill

Refaça a cronologia do passo 1, agora pedindo do jeito que você quer que fique sempre:

> Refaça a cronologia de `<caso do contencioso>`, em tabela, do mais antigo para o mais novo, com uma coluna para o documento de origem, e com as divergências numa seção separada no fim.

Quando estiver do jeito certo:

> Agora transforme isso numa skill desta pasta, chamada `cronologia-do-caso`, para eu usar em qualquer caso.

Teste no outro caso:

> Faça a cronologia de `<caso extrajudicial>`.

**Poste no chat:** quantos eventos a cronologia listou.

## 10. A skill pronta de reunião

> Faça a ata da reunião de primeiro atendimento de `<caso extrajudicial>`.

Abra a ata em `trabalho/` e o `pendencias.md`. **Poste no chat:** uma promessa que o escritório fez ao cliente.
