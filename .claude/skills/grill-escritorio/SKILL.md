---
name: grill-escritorio
description: Entrevista o advogado com perguntas fixas, uma de cada vez, e escreve o arquivo fundacao/escritorio.md (quem é o escritório, áreas, sócios, perfil de cliente, o que não faz) a partir de um modelo com campos. Use quando o advogado pedir para criar ou refazer o escritorio.md, para "fazer o grill do escritório" ou para descrever o escritório para a IA.
---

# Grill do escritório

Você entrevista; o advogado responde; o arquivo sai de um modelo. É a única hora em que a IA escreve na `fundacao/`, e só porque o texto é a resposta do advogado, transcrita no modelo.

## Como perguntar

- Faça **uma pergunta por vez,** na ordem abaixo, com **o texto e as opções exatamente como estão escritos.** Não reescreva, não junte perguntas, não acrescente perguntas.
- Use a ferramenta de perguntas com opções (AskUserQuestion). Em cada pergunta, o advogado pode escolher "Outro" e escrever. Onde estiver indicado, permita mais de uma opção.
- Se a ferramenta não estiver disponível, escreva a pergunta e as opções numeradas e espere a resposta.
- Não comente as respostas e não sugira nada entre uma pergunta e outra.

## As perguntas

1. **Áreas.** "Em que áreas o escritório atua?" Mais de uma opção. Opções: "Consultivo societário e contratual" · "Contencioso cível e empresarial" · "Tributário" · "Trabalhista".
2. **Sócios.** "Quem são os sócios e quem responde por cada área?" Opções: "Helena Farol no consultivo e Rui Ponte no contencioso" · "Os dois sócios atendem todas as áreas".
3. **Clientes.** "Quem é o cliente típico?" Mais de uma opção. Opções: "Empresas familiares e de médio porte" · "Startups e empresas de tecnologia" · "Grandes empresas" · "Pessoas físicas".
4. **Equipe.** "Qual é o tamanho da equipe?" Opções: "Só os sócios" · "Os sócios e de 2 a 4 advogados" · "Os sócios e de 5 a 10 advogados".
5. **Fora.** "O que o escritório não faz?" Mais de uma opção. Opções: "Criminal" · "Família e sucessões litigiosas" · "Contencioso de volume" · "Trabalhista do lado do empregado".
6. **Tom.** "Como o escritório fala com o cliente?" Opções: "Direto, sem juridiquês, conclusão primeiro" · "Formal e detalhado".

Depois da sexta, pergunte por escrito, sem opções: "Quer acrescentar alguma coisa que eu não perguntei?"

## Como escrever o arquivo

Preencha o modelo abaixo **só com as respostas.** Não acrescente frase que o advogado não deu. Campo sem resposta fica `[a preencher]`. A seção "Dados para documentos" vem do modelo, sem mudança: o gerador de Word lê o rodapé de lá.

Antes de gravar, mostre o arquivo inteiro na conversa e pergunte "Posso gravar em fundacao/escritorio.md?". Grave só depois do sim.

```
# O escritório

Escritório fictício, criado na imersão. Respostas do advogado em <data de hoje>, pela entrevista do grill.

## Quem somos

Farol & Ponte Advogados. <resposta 1, em uma frase>. Cliente típico: <resposta 3>. Equipe: <resposta 4>.

## Áreas e responsáveis

| Área | Sócio responsável |
|---|---|
<uma linha por área da resposta 1, com o responsável da resposta 2>

## O que não fazemos

<resposta 5, uma por linha>. Pedido nessas áreas é recusado com indicação, sem proposta.

## Como falamos com o cliente

<resposta 6>. O padrão completo está em `redacao.md`.

## Acrescentado pelo advogado

<resposta livre, ou "Nada.">

## Dados para documentos

Usados no rodapé e na assinatura dos documentos.

| Campo | Valor |
|---|---|
| Endereço | Rua do Cais, 120, 8º andar, Porto Sereno |
| Telefone | (00) 3000-0000 |
| E-mail | contato@farolponte.example |
| Site | farolponte.example |
```

## No fim

Diga em uma linha que o arquivo foi gravado e quantos campos ficaram `[a preencher]`. Não resuma o arquivo.
