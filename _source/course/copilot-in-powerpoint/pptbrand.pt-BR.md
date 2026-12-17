---
title: Modelos e temas: o que se mantém
source: b0609ba4
---
## TL;DR

Uma apresentação gerada tira o visual do **modelo** sobre o qual foi montada, então o modelo por onde você
começa decide o quanto você vai ter de reformular. O Copilot usa os **slides de exemplo, os espaços
reservados, as cores do tema e as fontes do tema** do modelo. Ele não usa formatação avulsa, e não redimensiona um texto que
transborda. Comece pelo modelo ou pelo kit de marca da In Company, e depois confira o que a geração não
resolve: texto transbordando, imagens e adequação do layout.

## Por que isso importa

"Dentro da identidade visual" soa como uma promessa. A página da Microsoft é mais cuidadosa. Ela descreve o
que o Copilot *lê* de um modelo, e o que acontece quando o modelo não dá informação suficiente. Saber a
diferença evita slides apresentados com texto saindo pela borda.

## Como funciona

### Comece pelo modelo, ou escolha uma marca

Abra o modelo da In Company antes de pedir qualquer coisa ao Copilot.

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Se a sua organização tiver configurado um **kit de marca** (*brand kit*), você pode escolhê-lo no painel do
Copilot: selecione **+**, depois **Selecionar marca** (*Select brand*), e escolha o kit. O Copilot então gera
com os modelos, as cores, as fontes e os recursos desse kit. O caminho foi conferido na interface em inglês;
os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### O que o Copilot tira de um modelo, e o que ele ignora

| O Copilot usa | O Copilot não usa |
|---|---|
| Os **slides de exemplo** do modelo e os layouts deles | **Formatação avulsa**: uma cor ou fonte que alguém definiu à mão num slide |
| Os **espaços reservados** (*placeholders*): o tipo, a posição e o tamanho deles | O **texto dentro dos espaços reservados**. Ele serve só de estilo, não é uma instrução |
| As **cores e fontes do tema** | **Instruções** digitadas nos slides do modelo, como *"coloque o logotipo aqui"* |
| Textos, formas, imagens e gráficos dos slides de exemplo | |

Se o modelo tiver poucos slides de exemplo, a Microsoft diz que o Copilot **recorre ao Slide Mestre** (*Slide
Master*), o que dá layouts mais simples. E um visual que depende de formatação manual não é transmitido.

### O que a geração não resolve

- **Texto transbordando.** A Microsoft diz que o Copilot não redimensiona fontes nem espaços reservados quando
  o texto é maior do que o espaço.

<!-- unknown since=2026-12 -->
- **Imagens.** O Copilot usa imagens de banco licenciadas ou gera imagens novas a partir do conteúdo do slide.
  Uma imagem gerada é marcada como *"Gerada por IA"* (*AI-generated*) nas anotações do orador. Qualquer um dos
  dois tipos pode ser irrelevante ou enganoso, e a Microsoft diz que as sugestões de design devem ser
  revisadas antes do uso.
<!-- /unknown -->

- **Adequação.** Um layout pode estar dentro da identidade visual e mesmo assim ser errado para o conteúdo: um
  layout de três colunas para um único ponto, um slide de foto para uma tabela.

### De quem é a responsabilidade pelo modelo

Fazer um modelo que o Copilot use bem é trabalho do responsável por ele: slides de exemplo suficientes,
espaços reservados de verdade em vez de caixas de texto, cores e fontes do tema definidas no Slide Mestre.

## Na prática na In Company

Você abre o modelo corporativo da In Company e monta a partir dele o briefing do `SOP70000101`
({{topic:pptmake}}). O slide de título, as cores e as fontes estão certos. Depois confira:

1. **O slide 3**, *Como a prioridade é definida*, tem texto passando da caixa. Corte o texto até o que um
   supervisor precisa, com as palavras do SOP, em vez de diminuir a fonte.
2. **O slide 2** tem uma foto de banco de um capacete num canteiro de obras, que não diz nada sobre
   notificações de qualidade. Apague-a, ou use uma foto que a planta aprovou.
3. **O slide 5** usa um layout simples, diferente do resto: talvez o modelo não tenha um slide de exemplo para
   ele. Escolha você mesmo um layout, e avise o responsável pelo modelo.

A apresentação agora tem a cara da In Company. O que ela *diz* ainda precisa ser conferido.

## Como usar bem

- **Corte palavras para resolver o transbordamento**, não a fonte.

<!-- unknown since=2026-12 -->
- **Confira cada imagem**, e leia as anotações do orador procurando *"Gerada por IA"* (*AI-generated*).
<!-- /unknown -->

- **Avise o responsável por um modelo fraco**, em vez de corrigir cada apresentação.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
Que o Copilot segue, no painel, instruções de layout, de imagem e de tamanho, e edita um slide que você
indicar. Se não seguir, edite à mão.
<!-- /unknown -->

### Diga a ele o que o modelo não consegue dizer (antes e depois)

<!-- unknown since=2026-12 -->
**Ponto de partida:** uma apresentação nova a partir do modelo da In Company, no **Modo Agente** (*Agent
Mode*), refinando o roteiro.
<!-- /unknown -->

**Prompt fraco:**

```text
Deixe com uma cara profissional.
```

**Resultado:** uma foto de banco na maioria dos slides, cada uma para conferir.

**Prompt melhorado:**

```text
Use só os layouts deste modelo. Não acrescente imagens. Mantenha cada slide com quatro tópicos de no máximo dez palavras, para que o texto caiba no espaço reservado.
```

**Confira:** todos os slides, procurando texto transbordando mesmo assim.

### Corte o texto que transborda, não a fonte

**Ponto de partida:** o slide 3 do briefing, com o texto saindo da caixa.

```text
No slide 3, corte o texto para três tópicos que caibam na caixa. Mantenha a redação do SOP para os níveis de prioridade. Não mude o tamanho da fonte.
```

**Confira:** o slide, e a redação dele contra o `SOP70000101`.

### Um layout adequado ao conteúdo

**Ponto de partida:** a mesma apresentação, com o slide 5 num layout simples.

```text
Mude o slide 5 para o layout que os slides 3 e 4 usam, deste modelo. Mantenha o texto dele como está.
```

**Confira:** se o texto não mudou. Se nenhum layout servir, avise o responsável pelo modelo.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma apresentação com as cores e fontes padrão | Ela foi começada numa apresentação em branco | Comece de novo pelo modelo, ou selecione o kit de marca |
| Layouts simples que não combinam com o modelo | Poucos slides de exemplo, então o Copilot recorreu ao Slide Mestre | Escolha você mesmo um layout; avise o responsável pelo modelo |
| Uma imagem irrelevante ou com cara de inventada | As imagens são de banco ou geradas a partir do texto do slide | Apague-a ou substitua-a |

## Termos-chave

**Modelo** (*template*): um arquivo `.potx` ou `.pptx` que define os layouts, as cores e as fontes de uma
apresentação.

**Kit de marca** (*brand kit*): os modelos, as cores, as fontes e os recursos aprovados de uma organização,
escolhidos no painel do Copilot.

**Slide Mestre** (*Slide Master*): o slide que define os layouts de base e o tema de um modelo.

**Espaço reservado** (*placeholder*): uma caixa num layout feita para ser preenchida, como um título ou uma
imagem.
