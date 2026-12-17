---
title: Como o Copilot vê o seu trabalho
intro: O que o Copilot consegue alcançar dentro da empresa, o que não consegue e o que você nunca deve entregar a ele. Tudo nos cinco módulos de aplicativos que vêm a seguir se apoia neste.
source: d0b9c458
---
## Para que serve este módulo

Os módulos anteriores trataram o Copilot como um modelo que trabalha a partir do que está à frente dele.
Este é sobre *o que chega à frente dele* no trabalho: o que o Copilot consegue alcançar dentro da empresa,
o que não consegue e o que você nunca deve entregar a ele. Todos os módulos de aplicativos depois deste se
apoiam nele, porque o Copilot no Word, no Excel, no PowerPoint, no Outlook e no Teams chega ao seu conteúdo
da mesma forma.

Ele cobre cinco coisas: como o Copilot responde a partir do conteúdo da sua própria organização, a regra de
permissões que limita o que ele consegue ver, por que às vezes ele não encontra um arquivo que você tinha
certeza de que ele acharia, o que não colar nele e uma lista curta para usar com responsabilidade o que ele
entrega.

## Antes de começar

{{module:how-copilot-works}}, principalmente {{topic:hallucination}}: este módulo é a fundamentação quando é
o Copilot quem faz a busca por você. {{module:prompting}} ajuda, mas não é obrigatório; {{topic:sensitive}}
parte do exemplo de injeção de prompt em {{topic:anatomy}}.

Reserve cerca de 45 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- explicar de onde vem a resposta do Copilot sobre o seu trabalho, e ler as citações dela para conferir se
  ele usou o documento certo;
- dizer por que dois colegas podem receber respostas diferentes para a mesma pergunta, e o que isso diz
  sobre acesso;
- reconhecer o compartilhamento excessivo quando o Copilot o revela, e saber o que fazer a respeito;
- percorrer as quatro causas quando o Copilot não encontra um arquivo, e conseguir a resposta mesmo assim;
- decidir se um documento pode ir para um assistente, e para qual assistente;
- usar seis princípios como verificação de respostas sobre pessoas, decisões ou qualquer coisa que saia das
  suas mãos.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

A maioria dos exemplos gira em torno de uma instrução de trabalho, a `SWI70000318`, *Cladding Preparation
and Inspection*. Ela está publicada como PDF na biblioteca Controlled Documents, resumida numa página
separada do site Standards e é revisada num site da engenharia que o pessoal da produção não consegue
abrir. Quem consegue abrir cada uma dessas versões, e de qual delas veio uma resposta, é a maior parte do
que este módulo ensina.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. O Copilot responde à sua pergunta sobre a espessura do revestimento com um valor e uma citação correta da tabela-resumo do site Standards. Cada palavra é real. Por que você ainda poderia não usar a resposta?</summary>

Porque o resumo não é o documento que rege o assunto. A própria página do Standards diz que a instrução de
trabalho prevalece onde as duas divergirem, então o valor só está certo se o resumo estiver atualizado, e a
resposta não tem como dizer isso. Uma resposta fundamentada é tão boa quanto o documento que ela encontrou.
Abra a citação e depois pergunte de novo, citando a `SWI70000318`. Releia {{topic:tenantgrounding}}.
</details>

<details>
<summary>2. A resposta de um colega à mesma pergunta cita um documento que a sua nunca menciona. Um de vocês está recebendo uma resposta com defeito?</summary>

Provavelmente nenhum dos dois. O Copilot só usa o que cada pessoa poderia abrir por conta própria, então
cada busca alcançou conteúdos diferentes. Compare as citações, não a redação. Se o documento citado na
resposta dele é um de que você precisa para o seu trabalho, peça a ele ou ao responsável pelo documento. O
Copilot nunca amplia o acesso de ninguém. Releia {{topic:visibility}}.
</details>

<details>
<summary>3. O Copilot reproduz um trecho de um rascunho de revisão salarial de outro departamento, com uma citação. Você consegue abrir o arquivo. O que você faz?</summary>

Não use, não encaminhe e avise o responsável pelo arquivo ou pelo site de que ele está compartilhado em
excesso. O Copilot não quebrou nada: o arquivo já estava aberto para você, e o Copilot o encontrou porque
pesquisa tudo o que você consegue abrir. Isso faz dele a forma mais rápida que a sua organização tem de
descobrir erros de compartilhamento. Conseguir abrir algo não significa que aquilo era para você. Releia
{{topic:visibility}}.
</details>

<details>
<summary>4. Um procedimento que você sabe que existe não é encontrado. Você consegue abri-lo, e ele é um PDF comum na biblioteca Controlled Documents. Qual é a causa mais provável que sobra, e o que você faz agora?</summary>

A idade. Permissões e formato estão descartados, e a biblioteca é um lugar que o Copilot pesquisa, então a
causa que sobra na lista é o arquivo ser novo demais para já ter sido indexado. Documentos novos num site
compartilhado são indexados diariamente. Anexe o arquivo, ou cite-o pelo nome no prompt: isso pula a busca
e lhe dá uma resposta que você consegue conferir. Releia {{topic:missingcontent}}.
</details>

<details>
<summary>5. Você quer um resumo da especificação de um cliente com o rótulo *Confidential*. Um colega sugere um site de IA gratuito, "para o rótulo não atrapalhar". O que há de errado nisso, e qual é o caminho melhor?</summary>

O rótulo não está atrapalhando. Ele está dizendo como a sua organização classifica o arquivo, e um site
para consumidores fica inteiramente fora das proteções da sua organização. O caminho melhor é o Copilot de
trabalho, conectado com a sua conta de trabalho, em que o resumo pode herdar o rótulo. Antes, confira se o
contrato com o cliente permite, de fato, que o documento vá para uma ferramenta de IA, perguntando ao responsável
por ele. Releia {{topic:sensitive}}, e {{topic:rai}} para assumir a responsabilidade pelo que você enviar
depois.
</details>
