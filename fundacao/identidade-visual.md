# Identidade visual dos documentos

Escritório fictício. O padrão abaixo foi inventado para a aula.

Este arquivo descreve como os documentos do escritório devem parecer. A skill `documento-padrao` lê daqui o nome, as cores e as fontes, e as skills que geram documentos (proposta, ata, parecer) chamam essa skill em vez de repetir as regras. Para mudar a aparência dos documentos, mude as tabelas deste arquivo.

## Marca

- **Nome:** Farol & Ponte Advogados.
- **Assinatura:** "Direito empresarial com clareza."
- **Logotipo:** o nome por extenso, em caixa-alta, com um traço fino acima. Sem símbolo.

## Cores

| Uso | Cor | Código |
|---|---|---|
| Títulos e traços | Azul petróleo | `#12404A` |
| Destaques e números | Âmbar | `#C8862B` |
| Texto corrido | Grafite | `#2B2B2B` |
| Fundo de tabelas e quadros | Areia clara | `#F4EFE6` |

O âmbar é destaque, não cor de texto longo. Nunca mais de um destaque por página.

## Tipografia

| Uso | Fonte | Tamanho |
|---|---|---|
| Títulos | Georgia | 15 |
| Texto | Calibri | 11 |

- **Títulos:** com serifa, em azul petróleo.
- **Texto:** sem serifa, entrelinha 1,4.
- **Alinhamento:** justificado no texto corrido; à esquerda em listas e tabelas.

## Estrutura de uma proposta

1. **Capa.** Logotipo no alto, título do documento, nome do cliente e data. Fundo em azul petróleo, texto em branco.
2. **Cabeçalho das páginas internas.** Logotipo pequeno à esquerda e nome do cliente à direita, com um traço fino em âmbar embaixo.
3. **Rodapé.** Endereço, telefone e número da página.
4. **Seções numeradas,** com título em azul petróleo e um traço em âmbar à esquerda.
5. **Tabela de honorários** com fundo areia e valores em negrito.
6. **Página de aceite** com data, local e campos de assinatura.

## Redação nos documentos

- Frases curtas, sem latim desnecessário.
- Valores sempre com número e por extenso na primeira ocorrência.
- O cliente é tratado pelo nome ou por "a Contratante"; o escritório, por "Farol & Ponte".
- Nenhum documento sai do escritório com marcação de rascunho, comentário ou campo vazio. A versão que circula para aprovação interna leva a marca de minuta no cabeçalho; a versão final só é gerada depois do aval do sócio.

## Formato de entrega

Documento do Word, com uma versão em PDF para envio. Nome do arquivo: `Proposta - <cliente> - <tema> - <aaaa-mm-dd>`. A minuta para aprovação leva `MINUTA - ` na frente do nome.
