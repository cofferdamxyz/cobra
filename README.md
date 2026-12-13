# COBRA: Cofferdam Occupations Brazil

<img src="assets/png/cobra-emblem.png" width="120" alt="Logotipo do COBRA: uma cobra verde enrolada como um C, fumando cachimbo, num distintivo amarelo de borda vermelha com uma faixa azul onde se lê COBRA">

Ocupações e competências do ESCO em português do Brasil. Cada conceito é um conceito do ESCO v1.2.1 (com o seu
URI, o seu grupo da ISCO-08 e as suas relações), e os rótulos em português do Brasil são escritos pelo Cofferdam.

Versão 0.3.0 (2026-12-13). Licença CC BY 4.0 ([LICENSE](LICENSE)); créditos em [NOTICE](NOTICE). English:
[README.en.md](README.en.md).

Não é uma classificação oficial. A Comissão Europeia, a OIT, o IBGE e o Ministério do Trabalho e Emprego não
revisaram nem endossaram este conjunto de dados.

## Por que o COBRA

Quem procura trabalho ou contrata no Brasil escreve em português do Brasil, mas o padrão internacional de
ocupações e competências não fala essa língua: o ESCO, da Comissão Europeia, tem rótulos em português europeu, e a
CBO 2002, a classificação oficial do Brasil, tem estrutura própria, sem o pilar de competências do ESCO. Um currículo
ou uma vaga brasileira não tinham um vocabulário aberto que o levasse ao mesmo padrão usado no resto do mundo.

O COBRA é esse vocabulário: as 3.039 ocupações e as 13.939 competências do ESCO com rótulos no
português que o Brasil escreve, aberto sob CC BY 4.0 para portais de vagas, sistemas de RH, pesquisa e governo. O
nome é uma homenagem à Força Expedicionária Brasileira, a FEB, cuja cobra fumando lembra que o que diziam ser
improvável aconteceu ([Sobre o nome](#sobre-o-nome)).

## No Cofferdam

O COBRA é o vocabulário brasileiro do motor de trabalho do Cofferdam. Quando alguém descreve o próprio cargo ou uma
competência com as próprias palavras, num currículo ou numa vaga, o motor procura essa frase entre os rótulos do
COBRA, ao lado dos do ESCO, e chega à ocupação ou à competência do ESCO que ela nomeia. É isso que liga um
trabalhador a vagas, e uma empresa a pessoas, pelo que fazem, e não pelas palavras que cada um escolheu. As
correções que as pessoas fizerem no Cofferdam passam pelo mesmo processo e entram nas próximas versões.

## O que há aqui

| arquivo | linhas | conteúdo |
|---|---|---|
| `data/occupations_ptBR.csv` | 3.039 | as colunas de ocupações do ESCO, mais `preferredLabelPtBR`, `altLabelsPtBR`, `labelSourcePtBR`, `cbo2002Code`, `cbo2002Relation` |
| `data/skills_ptBR.csv` | 13.939 | as colunas de competências do ESCO, mais as três colunas PtBR |
| `data/labels_ptBR.csv` | 45.057 | um rótulo brasileiro por linha: conceito, rótulo, papel, origem, decisão |
| `data/ISCOGroups_ptBR.csv` | | os grupos da ISCO-08, com o nome da COD 2010 do IBGE como rótulo brasileiro |
| `data/skillGroups_ptBR.csv` | 640 | os grupos de competências do ESCO, mais as três colunas PtBR |
| `data/occupationSkillRelations_ptBR.csv`, `data/broaderRelations*_ptBR.csv`, `data/skillSkillRelations_ptBR.csv` | | as relações do ESCO como são, com os rótulos em português do Brasil |

As colunas próprias do ESCO (`preferredLabel`, `altLabels`, `description`...) continuam com o texto do ESCO em
português europeu.

## Cobertura

- Ocupações: 2.920 de 3.039 com um rótulo preferido brasileiro (1.942 com a forma
  feminina), 11.917 rótulos alternativos; as outras 119 mantêm o rótulo do ESCO em
  português europeu, marcado `esco-pt-PT`.
- Competências: 13.666 de 13.939 com um rótulo preferido brasileiro, 13.021
  rótulos alternativos; as outras 273 mantêm o rótulo do ESCO.
- Grupos de competências: 634 de 640 com um nome brasileiro; os outros 6
  mantêm o nome do ESCO.
- 2.571 ocupações trazem um código da CBO 2002 (só o código).

## Como os rótulos foram feitos

1. **Gerados.** Um modelo aberto (Gemma 4 26B-A4B) leu o texto do próprio ESCO para cada conceito (rótulos em
   inglês, espanhol e português, a descrição em inglês, o grupo da ISCO-08, os conceitos mais amplos, mais
   específicos e vizinhos) e, para as ocupações, o nome do grupo na COD 2010 do IBGE, e escreveu um rótulo
   preferido brasileiro, a forma feminina e alternativas. Ele nunca viu um título da CBO nem um anúncio de vaga.
2. **Verificados.** Um rótulo fica retido quando é rótulo de outro conceito no ESCO (em qualquer língua), quando
   dois conceitos o reivindicam, quando é título de um grupo da ISCO-08, quando junta dois rótulos em um, quando
   abrevia o gênero ("/a", "(a)"), ou quando a verificação vetorial (EmbeddingGemma 2) o encontra longe da
   descrição do seu conceito, mais perto da descrição de outro conceito ou quase igual ao rótulo de outro
   conceito, com limites tirados dos próprios rótulos do ESCO.
3. **Revisados.** Os rótulos de ocupação que passam pelas verificações são revisados pelo GPT Astra 6.3; os de
   competência, por um modelo aberto (Qwen3 32B), com o GPT Astra 6.3 decidindo onde as verificações e o Qwen
   discordam. Um rótulo fica só quando as verificações e a revisão concordam (a coluna `decidedBy` diz como).
4. **Registro formal.** Os rótulos preferidos usam registro formal: palavras portuguesas ou empréstimos que o
   português do Brasil já escreve como seus (manicure, marketing, software). Onde o rótulo preferido era jargão de
   mercado sem tradução, um título formal assume o lugar e o termo de mercado fica como alternativo
   (107 conceitos; por exemplo "Instalador de sistemas de chuveiros automáticos de
   incêndio", com "Instalador de sprinklers" como alternativo). Em
   vagas publicadas no Brasil, o título formal aparece mais vezes em quatro de seis pares medidos.
5. **Mais títulos.** Anúncios e currículos no Brasil nomeiam uma ocupação de mais maneiras do que a primeira
   etapa escreveu. Uma segunda etapa mostrou ao gerador os títulos já listados e pediu outros que vagas e
   currículos usam ("Auxiliar de ...", "Ajudante de ...", "Encarregado de ...", formas curtas, termos de mercado);
   eles passam pelas mesmas verificações, por um modelo aberto (Qwen3 32B) e por uma revisão formal estrita do GPT
   Astra 6.3, que decide cada título que leu (8.560 títulos).
6. **Segunda tentativa.** Um conceito sem rótulo preferido aprovado recebeu um segundo pedido que nomeia os
   rótulos recusados, com as mesmas verificações e revisões (1.264 conceitos ganharam assim um rótulo
   brasileiro). Os nomes dos grupos de competências seguem o mesmo caminho, a partir só do texto do ESCO,
   revisados pelo GPT Astra 6.3.
7. **Títulos de mercado.** Títulos que vagas atuais no Brasil usam (vistos em ao menos três anúncios) viraram
   rótulos alternativos onde três famílias de modelos apontaram a mesma ocupação do ESCO, as verificações
   passaram, uma limpeza por regra (caixa, palavras desconhecidas, preposições que faltam) os aceitou e uma revisão
   formal estrita do GPT Astra 6.3 os manteve (59 títulos; `job-ad-titles`). Só o título entra, nunca o texto, a empresa, o local ou o
   link de um anúncio, e nenhum título do teste abaixo está entre eles.
8. **Reserva.** Um conceito sem rótulo preferido aprovado mantém o rótulo do ESCO em português europeu, marcado
   `esco-pt-PT`; nunca um rótulo adivinhado.

## Qualidade

Uma amostra estratificada de 400 rótulos da versão de trabalho foi lida pela equipe do Cofferdam, com registro
formal estrito (siglas técnicas usuais permitidas):

| rótulos | linhas | certos | incertos | errados | errados, intervalo de 95% |
|---|---|---|---|---|---|
| todos os rótulos brasileiros | 360 | 308 | 23 | 29 | 5,7% – 11,3% |
| português europeu do ESCO (reserva) | 40 | 14 | 10 | 16 | 26,4% – 55,4% |
| ocupação, preferido | 120 | 102 | 10 | 8 | 3,4% – 12,6% |
| ocupação, alternativo | 60 | 55 | 2 | 3 | 1,7% – 13,7% |
| competência, preferido | 120 | 109 | 6 | 5 | 1,8% – 9,4% |
| competência, alternativo | 60 | 42 | 5 | 13 | 13,1% – 33,6% |

Uma segunda leitura independente das mesmas 400 linhas (Claude Fable 5.2) concorda em 383 delas
e encontra 16 de 360 rótulos brasileiros errados pelo uso comum no Brasil,
contra 29 da equipe pelo registro formal: entre 4% e 8% de erro, conforme o registro. A
amostra é anterior a duas correções (rótulos duplos retidos, títulos formais) e aos acréscimos da versão 0.2.0
(mais títulos, segunda tentativa, grupos de competências), que nenhuma leitura humana revisou ainda.

Medida contra os títulos da CBO 2002, como referência externa (o gerador nunca viu um deles; correspondência exata,
sem acentos e maiúsculas): 3,9% dos rótulos brasileiros de ocupação são um título
da CBO (5,2% dos rótulos do ESCO em português europeu), e 83,8%
deles são títulos de uma ocupação da CBO do mesmo grupo de base da ISCO-08 (76,1%
para o ESCO);
381 rótulos que não estão no ESCO são títulos da CBO.

Uma segunda amostra, de 300 rótulos acrescentados nas versões 0.2.0 e 0.3.0, foi lida pela mesma equipe e com o
mesmo registro formal estrito:

| acréscimo | linhas | certos | incertos | errados | errados, intervalo de 95% |
|---|---|---|---|---|---|
| mais títulos de ocupação | 60 | 42 | 11 | 7 | 5,8% a 22,2% |
| títulos de mercado | 60 | 23 | 9 | 28 | 34,6% a 59,1% |
| segunda tentativa, ocupações | 60 | 43 | 8 | 9 | 8,1% a 26,1% |
| segunda tentativa, competências | 60 | 45 | 11 | 4 | 2,6% a 15,9% |
| grupos de competências | 60 | 54 | 3 | 3 | 1,7% a 13,7% |

Os rótulos que a equipe achou errados ou incertos foram corrigidos pelo rótulo formal que ela indicou, ou retirados
(origem `team-review`); os títulos de mercado passaram depois por uma limpeza por regra (caixa, palavras
desconhecidas, preposições que faltam) e por uma revisão formal estrita do GPT Astra 6.3, e os títulos que só o
Qwen tinha aprovado na etapa de mais títulos foram revisados de novo pelo GPT Astra 6.3.

### Como camada de busca

Os rótulos de ocupação do COBRA foram acrescentados ao índice do buscador do Cofferdam (EmbeddingGemma 2 ajustado
no ESCO), ao lado dos rótulos do próprio ESCO, e testados em 395 títulos atuais de vagas no Brasil (vistos
em ao menos 3 anúncios), buscados com frases tiradas dos rótulos do COBRA e com os títulos mais
anunciados, de modo que nem a CBO nem o COBRA escolheram as palavras do teste; a ocupação que cada título nomeia
foi escolhida por três famílias de modelos. O grupo de base da ISCO-08 certo em primeiro lugar: 58,7%
só com os rótulos do ESCO, 65,1% com os do COBRA (+6,3 pontos, intervalo de 95% de +1,5 a
+11,1); com os títulos da própria CBO acrescentados do mesmo modo, 62,3% (COBRA +2,8 pontos,
de -1,8 a +7,3). 121 dos 395 títulos são, palavra por palavra, um rótulo do COBRA (os títulos da CBO: 111), em parte porque as buscas partiram dos rótulos do COBRA; nos outros 274, o ganho do COBRA é de +1,8 pontos (de -4,0 a +7,7).

## Colunas acrescentadas

- `preferredLabelPtBR`: o rótulo preferido brasileiro; para uma ocupação, "masculino/feminino" quando diferem,
  como o ESCO escreve os seus rótulos em português.
- `altLabelsPtBR`: rótulos alternativos brasileiros, um por linha; as duas formas de gênero do preferido também
  aparecem aqui, como no ESCO.
- `labelSourcePtBR`: a origem do rótulo preferido: `cofferdam-generated:<etapa>`, `esco-pt-PT` ou `ibge-cod-2010`.
- `cbo2002Code`, `cbo2002Relation`: o código da CBO 2002 da ocupação e como foi ligado: `agreed` (os modelos
  concordaram com a evidência), `chosen` (a maioria de três famílias de modelos o escolheu), `evidence` (só a
  evidência). Nenhum título, sinônimo ou descrição da CBO está incluído.
- Em `labels_ptBR.csv`, `role` é `preferred`, `feminine` ou `alternative`; `decidedBy` diz quem concordou:
  `gates+astra`, `gates+qwen` ou `astra`, com `:promoted` quando um alternativo aprovado assumiu o lugar do
  preferido, `:formal` para um título formal e `:register` para o termo de mercado que ele substituiu;
  `:retry` para a segunda tentativa, `panel:3of3+astra` para um título de mercado, `team-review` para uma correção
  da equipe; `fallback` marca o rótulo do ESCO mantido como reserva. As etapas:
  `occupations`, `skills`, `feminine-forms`, `formal-titles`, `more-titles`, `occupations-retry`, `skills-retry`,
  `skill-groups` e `earlier-run` (uma execução anterior do mesmo gerador). Os grupos de competências aparecem com
  `conceptType` `skillgroup`.

## Limites conhecidos

- As descrições e definições continuam no texto do ESCO em português europeu; só os nomes são brasileiros.
- Onde o ESCO classifica um conceito de modo próprio, o conjunto segue o ESCO (por exemplo, "metrologist" está no
  grupo 2112 da ISCO-08, meteorologistas).
- Os rótulos alternativos de competências erram mais do que os preferidos (ver a tabela).

## Correções

Encontrou um erro? Abra uma issue com o URI do conceito e o rótulo. Nenhum rótulo é editado à mão: as correções
passam pelo mesmo processo e saem na próxima versão ([CHANGELOG.md](CHANGELOG.md)).

## Sobre o nome

COBRA é uma homenagem à Força Expedicionária Brasileira (FEB). Em 1943 dizia-se que era mais fácil uma cobra fumar
um cachimbo do que a FEB ir para a guerra; a FEB foi, e seus soldados, os pracinhas, adotaram a cobra fumando como
símbolo e o lema "A cobra vai fumar!". O logotipo retoma as cores e a cobra fumando do distintivo da FEB, em
reconhecimento aos pracinhas. Não é o distintivo militar nem tem relação com o Exército Brasileiro. Os arquivos e o
modo de uso estão em [assets](assets/README.md).

## Como citar

Cofferdam Inc. (2026). COBRA: Cofferdam Occupations Brazil, versão 0.3.0. CC BY 4.0. Construído sobre o
ESCO v1.2.1 da Comissão Europeia.
