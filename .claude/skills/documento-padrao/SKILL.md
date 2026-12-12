---
name: documento-padrao
description: Gera documentos do Word no padrão visual do escritório (capa, cabeçalho, rodapé, cores, fontes, tabelas e página de assinatura) a partir de um texto em Markdown. Use sempre que um documento do escritório precisar sair em Word ou PDF com a identidade visual da casa, como proposta de honorários, parecer, relatório, ata ou carta ao cliente, mesmo que o pedido não cite "identidade visual" ou "padrão". Use também quando outra skill terminar um texto que vai para o cliente. Não escreva código novo para montar o Word: rode o script desta skill.
---

# Documento no padrão do escritório

Esta skill transforma um texto pronto num documento do Word com a aparência da casa. Ela cuida só da forma. O conteúdo vem de quem chamou: você, o advogado, ou outra skill.

O trabalho é feito por um script, e não por você, por um motivo: a aparência do documento tem de ser a mesma todas as vezes. Se cada documento fosse montado do zero, cada um sairia um pouco diferente.

## De onde vem a aparência

O script lê a base de conhecimento do escritório:

- `fundacao/identidade-visual.md`: nome, assinatura da marca, cores e fontes (seções "Marca", "Cores" e "Tipografia").
- `fundacao/escritorio.md`: endereço, telefone e site para o rodapé (seção "Dados para documentos").

Para mudar a aparência, mude esses arquivos. Não mexa no script. A cada execução, ele informa quais cores e fontes usou e de onde as leu; confira essa linha.

## Como gerar

1. Escreva o conteúdo num arquivo `.md`, no formato descrito abaixo.
2. Rode o script, que fica na pasta desta skill:

```bash
python3 <pasta desta skill>/scripts/gerar_docx.py "<entrada.md>" "<saída.docx>"
```

3. Leia o que o script imprimiu: o caminho do arquivo, a versão (minuta ou final), a identidade usada, a contagem do conteúdo e as pendências.
4. Confira a contagem contra o texto. Se o texto tem dez seções e o script contou oito, há um título mal formatado.

O script só usa o Python padrão e não instala nada. Se `python3` não existir, tente `python`. Acrescente `--pdf` para gerar também o PDF; isso exige o LibreOffice, e sem ele o script avisa e você orienta o advogado a exportar pelo Word.

## Minuta e versão final

Sem nenhuma opção, o documento sai como **minuta**: leva a marca "MINUTA PARA APROVAÇÃO INTERNA. NÃO ENVIAR." na capa e no cabeçalho, e "MINUTA - " na frente do nome do arquivo. É a versão que circula dentro do escritório.

A versão **final** sai com `--final`, limpa, e só deve ser gerada depois que o advogado responsável disser que aprovou. Não gere a final por conta própria: a marca de minuta existe para que um documento não aprovado não seja enviado por engano.

O que ainda não se sabe é escrito no texto como `[PENDENTE: o que falta]`. Na minuta, cada pendência aparece em destaque. Com `--final`, o script se recusa a gerar enquanto houver alguma, e lista todas. Não contorne isso apagando a marcação: resolva a pendência com o advogado.

## Formato do arquivo de entrada

O arquivo começa com um cabeçalho entre duas linhas `---`, que alimenta a capa:

```
---
documento: Proposta | Contrato de honorários
titulo: Reorganização societária
cliente: Nome do cliente
data: 14 de dezembro de 2026
---
```

`titulo`, `cliente` e `data` são obrigatórios. Não repita esses dados no corpo, nem o nome do escritório: a capa e o cabeçalho já os trazem.

No corpo, use só o que o script entende:

| Para ter | Escreva |
|---|---|
| Seção, com o traço lateral | `## 1. Nome da seção` |
| Subseção | `### Nome` |
| Parágrafo | Uma linha de texto, com linha em branco antes e depois |
| Negrito e itálico | `**texto**` e `*texto*` |
| Lista | `- item` |
| Lista numerada | `1. item` |
| Tabela | Tabela comum do Markdown, com `\|` e a linha `\|---\|` |
| Quadro em destaque | `> texto` |
| Página nova | `[quebra de página]`, sozinho na linha |
| Campo de local e data | `[local e data]`, sozinho na linha |
| Campo de assinatura | `[assinatura: Nome \| Qualificação]`, sozinho na linha |
| Algo que falta saber | `[PENDENTE: o que falta]` |

Não use `#` de um só símbolo, imagens, nem HTML. Não desenhe linhas de assinatura com `____`: use o campo de assinatura, que sai alinhado.

Um exemplo de página de aceite:

```
[quebra de página]

## 10. Aceite

De acordo com os termos desta proposta.

[local e data]

Pela Contratante:

[assinatura: Maria Souza | Sócia administradora]

Pelo escritório:

[assinatura: Helena Farol | Sócia, Farol & Ponte Advogados]
```

## Nome do arquivo

O padrão de nomes está em `fundacao/identidade-visual.md`, na seção "Formato de entrega". Passe o nome completo como segundo argumento, entre aspas, sem "MINUTA": o script acrescenta sozinho quando é o caso.

## Ao terminar

Diga ao advogado onde está o arquivo, se é minuta ou final, e quais pendências restam. Se o script avisou que não achou a base ou alguma cor, diga isso também: o documento saiu com um padrão genérico, e não com o da casa.
