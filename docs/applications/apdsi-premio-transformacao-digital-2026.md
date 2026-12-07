<!-- not-submitted:start -->
**PREPARADA 2026-12-07 — POR SUBMETER — prazo 2026-12-18 (Art. 10.º).**
Categoria **c) Promoção da Sociedade mais Inovadora e Digital** (Art. 2.º, n.º 2).
Formulário: `https://pt.surveymonkey.com/r/PremioTD2026`. Entidade candidata:
MBU iNtelligence, Lda (NIPC 506988198). Falta: Anexos 1 e 2 assinados (n.º de
Cartão de Cidadão e validade).

O texto abaixo é a substância da candidatura, estruturada nos termos do Artigo
4.º, n.º 2 e redigida em português (Art. 4.º, n.º 4). Tudo o que está entre
marcas `not-submitted` fica fora do PDF entregue; o PDF é gerado por
`python3 scripts/build_submission_pdf.py` e cabe nas 5 páginas A4 exigidas pelo
Art. 4.º, n.º 3.
<!-- not-submitted:end -->

# Prémio Transformação Digital 2026 — Candidatura

**globalpeace.ai — infraestrutura aberta de inteligência para a paz**

| | |
|---|---|
| **a. Prémio** | Prémio Transformação Digital, 6.ª edição (2026), APDSI |
| **b. Categoria** | **c) Promoção da Sociedade mais Inovadora e Digital** |
| **c. Projeto** | globalpeace.ai — `https://globalpeace.ai` |
| **d. Autores** | Ricardo Andorinho, porta-voz do grupo de trabalho — contact@globalpeace.ai. Conceção, arquitetura e desenvolvimento; contribuições externas sob *Developer Certificate of Origin* |
| **e. Entidade** | MBU iNtelligence, Lda — NIPC 506988198, Évora, Portugal |

**f. Descrição da entidade.** A MBU iNtelligence é uma sociedade portuguesa
sediada em Évora, dedicada à conceção e operação de sistemas de informação e de
inteligência artificial aplicada. O globalpeace.ai é desenvolvido e operado a
partir de Portugal, com infraestrutura de produção na União Europeia, e
publicado sob licença livre AGPL-3.0 em repositório público. O enquadramento é
duplo e deliberado: **a entidade e a operação são portuguesas e europeias; o
objeto é global.** O modelo de financiamento compromete a transferência da
titularidade institucional para uma associação portuguesa sem fins lucrativos à
medida que o projeto escala, mantendo o bloqueio de bem público — código
aberto, sem *fork* proprietário.

---

## g. Sumário executivo

### g.1 O problema

As decisões diplomáticas e humanitárias preventivas assentam em informação
dispersa, re-reportada em cadeia até perder a origem. O risco não é a falta de
dados: é a **falsa confirmação** — três relatórios aparentemente independentes
que, a montante, são o mesmo relatório. Quando essa informação alimenta
decisões sobre populações em risco, o erro tem custo humano assimétrico. E a
adoção de IA neste domínio avança sem resposta à questão constitucional que a
própria APDSI colocou: **quem decide, e como se demonstra que decidiu um humano.**

### g.2 A solução

O globalpeace.ai transforma informação verificada em compreensão, diálogo e
ação preventiva, mantendo as decisões críticas sob responsabilidade humana.
Recolhe sinais, normaliza, avalia credibilidade, modela eventos e atores,
explica riscos e apresenta opções a instituições — **não decide, não atua, e
não substitui as estruturas existentes de prevenção, mediação e manutenção da
paz.** O pipeline é integralmente auditável:

```
fontes → ingestão → classificação → auditoria (regras) → auditoria (painéis de
agentes) → porta de promoção → revisão humana → agente de direitos humanos →
motor de soluções → publicação de snapshots
```

Correm quatro sistemas de agentes. **Nenhum deles pode verificar seja o que
for:** a verificação é exclusivamente uma decisão humana registada no *router*
de revisão. (1) **Seis mesas continentais × seis lentes analíticas** — crítica
de fonte, metodologia, contexto regional, corroboração, consistência temporal,
impacto humanitário. (2) **Agente de Direitos Humanos**, com um sistema
imunitário determinístico que acompanha cinco sinais vitais por país, um
auditor que audita os nossos próprios critérios e *commits*, e uma posição
pública publicada sem aprovação prévia do operador, **com as suas críticas à
plataforma publicadas na íntegra**. (3) **Painel de triagem de fontes**, com
promoção apenas por unanimidade. (4) **Motor de soluções**, que propõe
abordagens políticas e económicas citando os IDs dos eventos de evidência, com
atores habilitantes sempre institucionais — nunca uma pessoa identificada.

### g.3 Adequação ao objetivo do prémio *(critério 6.ª a)*

Este projeto adota tecnologias emergentes — sistemas agênticos de IA — num
domínio onde a sua adoção irresponsável é perigosa, e demonstra que **é
possível usá-las mantendo a responsabilidade humana estruturalmente
irrenunciável**, e não apenas declarada em política. Quatro âncoras normativas
publicadas são injetadas no *prompt* de cada agente que prioriza ou ordena, a
partir de uma única fonte de verdade em código (`pipelines/norms.py`):

| Âncora | Fonte | Significado operacional |
|---|---|---|
| Prevenção primeiro | *A New Agenda for Peace* (SGNU, 2023) | Mais cedo, mais perto da comunidade afetada, desescalante > tardio, remoto, reativo |
| Integridade da informação | *Global Digital Compact* (A/RES/79/1) | Apagões e períodos não verificáveis são sinal de risco, nunca ausência de risco |
| Impacto civil primeiro | *DPG Standard*, indicador 9 | Impacto populacional e tensão no sistema de saúde acima de considerações estratégicas ou económicas |
| **As máquinas propõem, os humanos dispõem** | **Carta da APDSI sobre a reforma da Carta da ONU** (espírito do Art. 86.º-C) | A saída de um agente é contributo consultivo para uma decisão humana, nunca uma ordenação final de países ou povos |

A quarta âncora é a proposta do **Grupo de Futuros da APDSI** para uma Nova
Carta das Nações Humanas. Não é uma citação de cortesia: está implementada como
restrição executável no comportamento de cada agente de priorização, e o
documento integral está preservado na documentação da plataforma. Qualquer
agente que ordene ou enfatize seja o que for tem de conseguir dizer qual das
âncoras determinou a escolha.

### g.4 Caráter inovador *(critério 6.ª b)*

**1. A IA produz dúvida, não confiança.** O padrão dominante usa modelos para
atribuir pontuações de credibilidade. Aqui, seis agentes examinam o mesmo
resumo com lentes distintas e só podem levantar objeções; duas objeções
independentes constituem consenso e despromovem o veredito. **Um painel nunca
pode promover** — só despromover.

**2. Independência de corroboração derivada do título, não do domínio.** A
corroboração exige um segundo editor originário distinto, no mesmo país, em ±7
dias, identificado pela origem do relato e não pelo domínio que o aloja — de
modo que três agências num mesmo repositório contem como três e não como uma.
Ataca diretamente a falsa confirmação.

**3. Promoção que falha fechada.** Um evento só pode ser promovido se um painel
tiver efetivamente corrido sem objeções de consenso: **sem painel, não há
promoção.** Eventos que nomeiem atores, ou com coordenadas mais precisas do que
o nível de cidade, nunca são publicados automaticamente. As máquinas só podem
mover um evento a partir de `não verificado`; **qualquer decisão humana é
intocável por código.**

**4. Origem obscurecida.** A origem não tem qualquer caminho de entrada: publica
*snapshots* estáticos e um *worker* de borda serve todas as leituras públicas.
Os visitantes nunca alcançam a origem, e uma vulnerabilidade na API é
inalcançável a partir da Internet.

**5. Cada proposta declara o que a tornaria errada.** As 90 abordagens de paz
publicadas não são texto gerado: cada uma cita os IDs dos eventos de evidência
em que assenta, nomeia atores habilitantes exclusivamente institucionais,
enumera os riscos que corre e inclui um campo explícito — *o que tornaria esta
abordagem errada*. Uma recomendação que não consegue dizer como falharia não é
publicável. É a mesma doutrina da secção anterior aplicada à saída final: o
sistema entrega a um decisor humano aquilo de que ele precisa para discordar.

A vantagem não depende de nos acreditarem: o repositório é público e a licença
AGPL-3.0 impede a captura do projeto num serviço fechado.

### g.5 O sistema em números

Saída literal de `python3 scripts/public_metrics.py --markdown`, executado a
2026-12-07 contra a API pública de produção — reproduzível por qualquer pessoa,
sem credenciais e sem o nosso envolvimento:

| Indicador | Valor |
|---|---|
| Snapshot público gerado em | 2026-12-07T17:01:55+00:00 |
| Eventos publicados com rasto de verificação | 170, em 15 países |
| Repartição por estado de verificação | `ai_corroborated` 168, `verified` 1, `partially_verified` 1 |
| Eventos com decisão humana registada | 2 (1,2 % do corpo publicado) |
| Propostas de paz publicadas | 90 abordagens em 15 situações |
| Países com sistemas vitais avaliados | 59 |
| Prioridades ativas do Agente de Direitos Humanos | 24 |
| Línguas de origem processadas | inglês 163, francês 7 |
| Visitantes únicos | deliberadamente não medido (IPs nunca armazenados) |

Valores estruturais, que vivem no código e não na API: ciclo automático de **4
execuções/dia** em horas UTC fixas; **5 fontes institucionais** integradas (UN
News, ReliefWeb/OIM, UCDP GED, SIPRI, GeoNames); **14 897 eventos UCDP
georreferenciados** (GED 26.1, desde 2025-06-01); **até 36 analistas de IA por
ciclo**; **5 sistemas vitais** por país — segurança civil, estabilidade
populacional, segurança alimentar, sistema de saúde, acesso humanitário;
AGPL-3.0 em `github.com/randorinho/globalpeace`; nomeação a *Digital Public
Good* **GID0094392**, submetida a 2026-11-02 e em avaliação.

**A linha mais importante é a quarta.** Dos 170 eventos publicados, **168 estão
rotulados como corroboração automática e apenas 2 têm decisão humana
registada** — e são esses dois, e só esses, que o sistema afirma estarem
verificados. Um sistema construído para impressionar teria invertido esta
proporção com uma mudança de vocabulário. A rotulagem é literal, é visível no
rasto público de cada evento, e é a razão pela qual a plataforma pode ser
auditada em vez de acreditada.

Duas ausências são igualmente deliberadas. Não medimos visitantes, porque os
IPs nunca são armazenados e o tráfego do mapa base é intermediado para que o
fornecedor de *tiles* não veja os visitantes; o script reporta essa ausência
explicitamente em vez de a omitir em silêncio. E a fila de moderação de
contributos públicos não é pública, porque uma superfície de revisão aberta é o
maior vetor de manipulação da plataforma e não a alargamos à frente da política
que a governa.

### g.6 Impacto em eficiência e eficácia *(critério 6.ª c)*

| Indicador | Antes | Depois |
|---|---|---|
| Execuções do pipeline por dia | 48 (intervalo de 30 min) | **4**, em horas UTC fixas — **−91,7 %** |
| Teto de chamadas a modelos | sem teto | **120/dia UTC**, persistido, com re-armação automática |
| Travões independentes sobre o custo de IA | 0 | **3** — interruptor manual, teto diário, limitação por etapa |

A redução de 48 para 4 execuções foi uma decisão empírica, não uma poupança
cega: a fonte principal publica cerca de 69 relatórios/dia, enquanto a janela de
corroboração que condiciona a publicação é de ±7 dias. Quarenta e oito
execuções diárias não compravam frescura que algo a jusante conseguisse usar.

**O incidente que originou os controlos.** Entre 1 e 3 de novembro de 2026 a
plataforma gastou cerca de **187 USD em dois dias** — seis mesas de seis agentes
de modelo de fronteira a cada 30 minutos, em permanência. A chave foi revogada
e todas as chamadas passaram a atravessar um módulo único de salvaguarda, com
três propriedades inegociáveis: **degradação, não desligamento** (a ingestão, o
motor de regras e a publicação continuam; só a camada de agentes recua);
**ruidoso, nunca silencioso** (um sistema que deixa de pensar em silêncio é mais
perigoso do que um que para visivelmente); e **falha fechada na publicação** —
uma camada de agentes desativada significa que *nada de novo é publicado*, não
que se publique sem exame.

Para o cidadão: bem público digital em avaliação pela DPGA; acolhimento fiscal
pela Open Collective Europe (aprovado 2026-11-12); independência de
financiamento escrita em política — nenhum financiador acima de 30 % após a
fase inicial, e o financiamento nunca compra influência sobre a verificação,
os critérios ou as posições do Agente de Direitos Humanos. A participação
pública **nunca treina nada**: entra numa fila de moderação atrás de *honeypot*,
limitação de ritmo e filtro de dados pessoais, e nenhuma etapa do pipeline lê a
tabela de contributos. Acima de tudo vale a regra de segurança central: *se uma
informação puder pôr uma pessoa em perigo, a plataforma não a pode publicar
automaticamente — mesmo quando é verdadeira.*

### g.7 Potencial de replicação *(critério 6.ª d)*

Código e documentação públicos sob AGPL-3.0, com *releases* condicionados por
integração contínua e rastos de decisão apensos que um terceiro pode
inspecionar; os pipelines correm sem serviços externos para teste unitário.
**Replicável como método, não só como software:** a porta de promoção, a regra
de corroboração, a doutrina dos painéis e os travões de custo transferem-se
para qualquer domínio em que sistemas agênticos produzam informação destinada a
decisão humana responsável — saúde pública, regulação, supervisão financeira,
comunicação social. Publicamos condições absolutas por país e **nunca tabelas
classificativas**, o que torna a metodologia adotável por instituições que não
podem aceitar ordenações políticas. A replicação já começou ao nível da
governação: um convite formal a parceria universitária entrega publicamente as
falhas do sistema e pede critérios de investigação formais, com coautoria nos
critérios adotados e sem que o parceiro adquira poder editorial.

### g.8 Evidências e fundamentação *(critério 6.ª e)*

**A candidatura foi formalizada através do código**, pela mesma via das
submissões anteriores do projeto — a nomeação a *Digital Public Good* e o
pedido de acolhimento fiscal à Open Collective Europe, ambas preservadas em
`docs/applications/` com o texto tal como foi apresentado. Este documento não
foi redigido à parte do sistema: é um ficheiro do repositório público, sujeito
ao mesmo fluxo condicionado por integração contínua que o código de produção, e
as suas figuras são geradas por `scripts/public_metrics.py` contra a API
pública. A consequência é a que mais nos interessa submeter ao júri: **se algum
número desta candidatura deixar de ser verdadeiro, deixa de bater certo com um
comando que qualquer pessoa pode correr.**

```
git clone https://github.com/randorinho/globalpeace
python3 scripts/public_metrics.py --markdown
```

Declaramos também o que está fraco. A cobertura é estreita e a estreiteza é
estrutural: 170 eventos em 15 países, contra 59 países com sinais vitais
avaliados. Todos os países publicados estão genuinamente entre os mais
reportados — não há falsos positivos — mas a cobertura concentra-se em
países-piloto com alimentação dedicada. A hipótese em investigação é que a regra
de corroboração seja estruturalmente enviesada contra conflitos sub-reportados:
exigir um segundo editor independente no mesmo país em ±7 dias pode ser
inalcançável exatamente onde o reporte é mais escasso — ou seja, onde o alerta
precoce mais faz falta.

Na preparação da auditoria de dezembro encontrámos e corrigimos um impasse de
promoção: o seletor de trabalho só recolhia eventos nunca auditados, enquanto os
painéis correm uma vez por 24 horas — pelo que **79 eventos ficaram integral e
permanentemente impublicáveis**, com todos os componentes a reportar saúde
normal. Corrigido a 2026-12-01, sem alterar qualquer critério de promoção; o
corpo publicado mais do que duplicou nos seis dias seguintes.

Declaramo-lo porque é o modo de falha característico dos sistemas agênticos em
etapas: não uma resposta errada, mas uma **falha de vivacidade silenciosa**, em
que tudo está a correr e nada está a produzir. A prática exemplar que esta
candidatura submete ao júri não é a ausência de falhas — é a sua publicação
verificável, a par da posição crítica de um agente que audita o próprio
operador.

### g.9 Porquê esta categoria

A categoria *Promoção da Sociedade mais Inovadora e Digital* pede soluções
tecnológicas inovadoras focadas na resolução de problemas relevantes e na
promoção de instituições mais inovadoras e digitais. O problema que escolhemos
— saber se uma afirmação sobre uma população em risco é verdadeira, e quem
responde por essa decisão — é hoje um dos problemas digitais mais relevantes
que existem, e é também aquele em que a adoção apressada de IA causa mais dano.

Candidatamo-nos a um prémio da APDSI com doutrina da APDSI implementada como
restrição executável. A proposta do Grupo de Futuros para uma Nova Carta das
Nações Humanas afirma a primazia incondicional da responsabilidade humana e o
direito à explicação; neste sistema, isso não é uma adesão declarada, é a razão
pela qual 168 de 170 eventos publicados recusam o rótulo de «verificado», pela
qual nenhum painel de IA pode promover o que quer que seja, e pela qual um
agente independente publica as suas críticas ao operador sem aprovação prévia.
Se a transformação digital que vale a pena premiar é a que torna as
instituições mais capazes sem as tornar menos responsáveis, propomos esta
candidatura como um caso testável dessa tese — e deixamos ao júri os meios para
a testar.

**h.** Anexo 1 — declaração de aceitação do Regulamento: entregue assinada com
a candidatura. **i.** Anexo 2 — declaração de autorização de utilização de
imagem: entregue assinada com a candidatura.

<!-- not-submitted:start -->
---

### Conformidade com o Regulamento

| Requisito | Artigo | Estado |
|---|---|---|
| Entidade nacional responsável pela implementação | 3.º, n.º 1 | MBU iNtelligence, Lda (NIPC 506988198) |
| Representação por pessoa singular | 3.º, n.º 2 | Ricardo Andorinho, porta-voz |
| Estrutura a)–i) | 4.º, n.º 2 | Cumprida |
| Máximo 5 páginas A4 | 4.º, n.º 3 | Garantido por `scripts/build_submission_pdf.py`, que falha se exceder |
| Língua portuguesa | 4.º, n.º 4 | Cumprido |
| Segredo e licitude do tratamento de dados pessoais | 4.º, n.º 5 | A candidatura não recorre a dados pessoais de terceiros; a plataforma não armazena IPs de visitantes e não publica dados pessoais |
| Propriedade intelectual própria | 5.º | Código próprio sob AGPL-3.0; dados de origem republicados com atribuição |
| Submissão no formulário | 4.º, n.º 1 | `https://pt.surveymonkey.com/r/PremioTD2026` — por submeter |
| Prazo | 10.º | **Termina a 18 de dezembro de 2026** |

### Notas de submissão (não fazem parte da candidatura)

- **Incoerência de datas no Regulamento.** O Art. 10.º fecha as candidaturas a
  18 de dezembro de 2026, mas o Art. 11.º fixa a avaliação "até 20 de janeiro
  de **2026**", o Art. 12.º os finalistas a 27 de janeiro de 2026 e o Art. 13.º
  a entrega a 18 de fevereiro de 2026 — todas anteriores ao fecho das
  candidaturas. Presume-se 2027; a confirmar junto de `secretariado@apdsi.pt`.
  Não afeta o conteúdo desta candidatura.
- **Por preparar antes de submeter**: Anexos 1 e 2 assinados (exigem nome
  completo, n.º de Cartão de Cidadão e validade — não ficam no repositório).
- **Atualizar os números imediatamente antes de submeter**, correndo
  `python3 scripts/public_metrics.py --markdown` e substituindo a primeira
  tabela de g.5. O corpo publicado cresce entre execuções e uma candidatura que
  cita um valor de há duas semanas contradiz a sua própria tese.
- **Vantagem a sublinhar numa eventual fase de pré-seleção (Art. 7.º)**: a
  carta do Grupo de Futuros da APDSI é uma das quatro âncoras normativas
  injetadas em código em cada agente de priorização (`pipelines/norms.py`,
  `docs/references/apdsi-un-charter-reform.md`). É doutrina da própria APDSI
  implementada como restrição executável, não uma citação de circunstância.
- **O que não devemos suavizar se o júri nos consultar (Art. 7.º, n.º 3)**: a
  cobertura estreita, o incidente de custo de novembro, o impasse de promoção
  corrigido a 2026-12-01 e a proporção de apenas 2 decisões humanas registadas.
  São declarados em g.5 e g.8 por opção, e a coerência entre a candidatura e a
  resposta a perguntas é, aqui, parte da tese.
<!-- not-submitted:end -->
