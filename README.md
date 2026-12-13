# COBRA: Cofferdam Occupations Brazil

Ocupações e competências do ESCO em português do Brasil. Cada conceito é um conceito do ESCO v1.2.1 (com o seu
URI, o seu grupo da ISCO-08 e as suas relações), e os rótulos em português do Brasil são escritos pela Cofferdam.

Versão 0.1.2 (2026-12-13). Licença CC BY 4.0 ([LICENSE](LICENSE)); créditos em [NOTICE](NOTICE). English:
[README.en.md](README.en.md).

Não é uma classificação oficial. A Comissão Europeia, a OIT, o IBGE e o Ministério do Trabalho e Emprego não
revisaram nem endossaram este conjunto de dados.

## O que há aqui

| arquivo | linhas | conteúdo |
|---|---|---|
| `data/occupations_ptBR.csv` | 3.039 | as colunas de ocupações do ESCO, mais `preferredLabelPtBR`, `altLabelsPtBR`, `labelSourcePtBR`, `cbo2002Code`, `cbo2002Relation` |
| `data/skills_ptBR.csv` | 13.939 | as colunas de competências do ESCO, mais as três colunas PtBR |
| `data/labels_ptBR.csv` | 33.980 | um rótulo brasileiro por linha: conceito, rótulo, papel, origem, decisão |
| `data/ISCOGroups_ptBR.csv` | | os grupos da ISCO-08, com o nome da COD 2010 do IBGE como rótulo brasileiro |
| `data/skillGroups_ptBR.csv` | | os grupos de competências do ESCO (português europeu, marcado) |
| `data/occupationSkillRelations_ptBR.csv`, `data/broaderRelations*_ptBR.csv`, `data/skillSkillRelations_ptBR.csv` | | as relações do ESCO como são, com os rótulos em português do Brasil |

As colunas próprias do ESCO (`preferredLabel`, `altLabels`, `description`...) continuam com o texto do ESCO em
português europeu.

## Cobertura

- Ocupações: 2.762 de 3.039 com um rótulo preferido brasileiro (1.888 com a forma
  feminina), 3.174 rótulos alternativos; as outras 277 mantêm o rótulo do ESCO em
  português europeu, marcado `esco-pt-PT`.
- Competências: 12.536 de 13.939 com um rótulo preferido brasileiro, 11.940
  rótulos alternativos; as outras 1.403 mantêm o rótulo do ESCO.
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
5. **Reserva.** Um conceito sem rótulo preferido aprovado mantém o rótulo do ESCO em português europeu, marcado
   `esco-pt-PT`; nunca um rótulo adivinhado.

## Qualidade

Uma amostra estratificada de 400 rótulos da versão de trabalho foi lida pela equipe da Cofferdam, com registro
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
amostra é anterior a duas correções (rótulos duplos retidos, títulos formais).

Medida contra os títulos da CBO 2002, como referência externa (o gerador nunca viu um deles; correspondência exata,
sem acentos e maiúsculas): 6,8% dos rótulos brasileiros de ocupação são um título
da CBO (5,2% dos rótulos do ESCO em português europeu), e 84,9%
deles são títulos de uma ocupação da CBO do mesmo grupo de base da ISCO-08 (76,1%
para o ESCO);
277 rótulos que não estão no ESCO são títulos da CBO.

### Como camada de busca

Os rótulos brasileiros do COBRA foram acrescentados ao índice do buscador da Cofferdam (EmbeddingGemma 2 ajustado
no ESCO), ao lado dos rótulos do próprio ESCO:

- Em 1.488 sinônimos da CBO 2002 deixados de fora de toda escolha, o grupo de base da ISCO-08 certo em
  primeiro lugar passou de 33,4% para 36,8% (+3,4 pontos,
  intervalo de 95% de +1,7 a +5,1), e entre os cinco primeiros de
  61,8% para 64,5%. 58 rótulos do
  COBRA são iguais a um desses títulos (texto que o ESCO ou a COD do IBGE já davam à ocupação).
- Em 294 títulos atuais de vagas no Brasil (vistos em ao menos 3 anúncios; a ocupação
  que cada um nomeia escolhida por três famílias de modelos), o primeiro lugar certo passou de
  54,1% para 58,2% (+4,1 pontos, de 0,0 a
  +8,5); entre os cinco, de 89,5% para 89,1%.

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
  `fallback` marca o rótulo do ESCO mantido como reserva. A etapa `cofferdam-generated:earlier-run` é uma
  execução anterior do mesmo gerador.

## Limites conhecidos

- Os grupos de competências continuam em português europeu.
- Onde o ESCO classifica um conceito de modo próprio, o conjunto segue o ESCO (por exemplo, "metrologist" está no
  grupo 2112 da ISCO-08, meteorologistas).
- Os rótulos alternativos de competências erram mais do que os preferidos (ver a tabela).

## Correções

Encontrou um erro? Abra uma issue com o URI do conceito e o rótulo. Nenhum rótulo é editado à mão: as correções
passam pelo mesmo processo e saem na próxima versão ([CHANGELOG.md](CHANGELOG.md)).

## Como citar

Cofferdam Inc. (2026). COBRA: Cofferdam Occupations Brazil, versão 0.1.2. CC BY 4.0. Construído sobre o
ESCO v1.2.1 da Comissão Europeia.
