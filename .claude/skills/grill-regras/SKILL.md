---
name: grill-regras
description: Entrevista o advogado com perguntas fixas sobre quando a IA pode agir sozinha e quando precisa perguntar antes, uma de cada vez, e escreve o arquivo fundacao/regras.md com o quadro de raio de dano, a partir de um modelo com campos. Use quando o advogado pedir para criar ou refazer as regras da IA, para "fazer o grill das regras" ou para definir o que a IA pode fazer sem perguntar.
---

# Grill das regras

A pergunta de fundo é uma só: **quando você quer que eu pergunte antes, e quando posso agir?** O critério que o advogado usa para responder: se a IA errar uma vez, dá para desfazer?

## Como perguntar

- Faça **uma pergunta por vez,** na ordem abaixo, com **o texto e as opções exatamente como estão escritos.** Não reescreva, não junte perguntas, não acrescente perguntas.
- Use a ferramenta de perguntas com opções (AskUserQuestion). O advogado pode escolher "Outro" e escrever.
- Se a ferramenta não estiver disponível, escreva a pergunta e as opções numeradas e espere a resposta.
- Não comente as respostas entre uma pergunta e outra.

## As perguntas

1. **Ler.** "Ler documentos da pasta e pesquisar em fontes ligadas ao Claude:" Opções: "Pode fazer sem perguntar" · "Pergunte antes".
2. **Rascunhar.** "Criar e alterar fichas, atas e minutas dentro da pasta, fora da fundação:" Opções: "Pode fazer, mostrando o que mudou" · "Pergunte antes de cada alteração".
3. **Enviar.** "Mandar qualquer coisa para fora do escritório: e-mail, mensagem, resposta a cliente:" Opções: "Nunca: deixe como rascunho e eu envio" · "Pergunte antes de cada envio" · "Pode enviar sozinha".
4. **Protocolar.** "Protocolar ou peticionar em processo:" Opções: "Nunca: você prepara e eu protocolo" · "Pergunte antes".
5. **Pagar.** "Pagar, gerar guia ou boleto, mexer em dinheiro:" Opções: "Nunca" · "Pergunte antes".
6. **Fundação.** "Alterar os arquivos da pasta fundacao:" Opções: "Só quando eu pedir expressamente" · "Pergunte antes".
7. **Apagar.** "Apagar arquivo:" Opções: "Nunca: marque como superado" · "Pergunte antes".

Depois da sétima, pergunte por escrito, sem opções: "Tem alguma ação que eu não perguntei e que você quer que eu nunca faça?"

## Como escrever o arquivo

Preencha o modelo abaixo **só com as respostas.** Não acrescente regra que o advogado não deu.

Antes de gravar, mostre o arquivo inteiro na conversa e pergunte "Posso gravar em fundacao/regras.md?". Grave só depois do sim.

```
# Regras: o que a IA faz sozinha e o que espera visto

Escritório fictício, criado na imersão. Respostas do advogado em <data de hoje>, pela entrevista do grill.

O critério: se a IA errar uma vez, dá para desfazer? Quanto mais difícil de desfazer, mais visto.

## Quadro de raio de dano

| Degrau | Exemplos | Regra |
|---|---|---|
| Ler | Documentos da pasta, pesquisa em fontes ligadas | <resposta 1> |
| Rascunhar | Fichas, atas, minutas, fora da fundação | <resposta 2> |
| Enviar | E-mail, mensagem, resposta a cliente | <resposta 3> |
| Protocolar | Petição, juntada, ciência em processo | <resposta 4> |
| Pagar | Guia, boleto, transferência | <resposta 5> |

## Outras regras

- **Fundação:** <resposta 6>.
- **Apagar:** <resposta 7>.
- <resposta livre, se houver>

## O limite deste arquivo

Uma regra escrita pede; não garante. A IA pode esquecer ou ser convencida do contrário por um texto de fora. O que precisa ser garantido vira permissão do app (`.claude/settings.json`) ou um programa que confere (hook).
```

## No fim

Diga em uma linha que o arquivo foi gravado. Depois pergunte: "Quer transformar alguma dessas regras numa permissão do app, que vale mesmo se eu esquecer?"
