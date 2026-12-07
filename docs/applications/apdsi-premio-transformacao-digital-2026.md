# Prémio Transformação Digital 2026 (APDSI) — Candidatura

**PREPARADA 2026-12-07 — POR SUBMETER — prazo 2026-12-18 (Art. 10.º).**
Categoria **c) Promoção da Sociedade mais Inovadora e Digital** (Art. 2.º, n.º 2).
Formulário: `https://pt.surveymonkey.com/r/PremioTD2026`. Entidade candidata:
MBU iNtelligence, Lda (NIPC 506988198). Falta: Anexos 1 e 2 assinados (n.º de
Cartão de Cidadão e validade) e conversão para PDF dentro das 5 páginas A4.

O texto abaixo é a substância da candidatura, estruturada nos termos do Artigo
4.º, n.º 2 do Regulamento da 6.ª edição e redigida em português (Art. 4.º, n.º 4).

> **Esta candidatura é ela própria um artefacto do sistema a que se refere.**
> Vive no repositório público sob AGPL-3.0, com o mesmo histórico versionado,
> a mesma revisão por integração contínua e a mesma regra de documentação que o
> código que descreve. Os números da secção g.5 não são contados à mão: são
> produzidos por `scripts/public_metrics.py`, que lê exclusivamente a API
> pública e não autenticada da plataforma. O júri pode correr esse comando e
> reproduzir todos os valores aqui apresentados, sem o nosso envolvimento e sem
> acesso privilegiado. Uma afirmação desatualizada nesta candidatura é, por
> construção, uma discrepância reproduzível — não uma asserção inverificável.
>
> ```
> git clone https://github.com/randorinho/globalpeace
> python3 scripts/public_metrics.py --markdown
> ```

---

## a. Prémio a que se candidata

Prémio Transformação Digital — 6.ª edição (2026), APDSI.

## b. Categoria

**c) Promoção da Sociedade mais Inovadora e Digital.**

O projeto desenvolve uma solução tecnológica inovadora, focada na resolução de
um problema relevante — a deteção precoce de risco de violência e a qualidade
da informação que sustenta decisões preventivas — e aproxima instrumentos de
gestão e processos de governação de instituições que operam em contextos de
crise.

## c. Denominação do Projeto

**globalpeace.ai — infraestrutura aberta de inteligência para a paz**

## d. Autores e porta-voz

| | |
|---|---|
| Porta-voz do grupo de trabalho | Ricardo Andorinho |
| Contacto | contact@globalpeace.ai |
| Equipa | Ricardo Andorinho (conceção, arquitetura e desenvolvimento), com contribuições externas sob *Developer Certificate of Origin* (`CONTRIBUTING.md`) |

## e. Entidade onde o projeto foi desenvolvido

**MBU iNtelligence, Lda** — NIPC 506988198, Évora, Portugal.

## f. Breve descrição da entidade

A MBU iNtelligence é uma sociedade portuguesa sediada em Évora, dedicada à
conceção e operação de sistemas de informação e de inteligência artificial
aplicada. O globalpeace.ai é desenvolvido e operado a partir de Portugal, com
infraestrutura de produção alojada na União Europeia, e é publicado sob licença
livre AGPL-3.0 em repositório público.

O enquadramento geográfico é duplo e deliberado: **a entidade e a operação são
portuguesas e europeias; o objeto é global.** O modelo de financiamento
(`docs/FUNDING.md`) compromete a transferência da titularidade institucional
para uma associação portuguesa sem fins lucrativos à medida que o projeto
escala, mantendo o bloqueio de bem público — código aberto, sem *fork*
proprietário.

---

## g. Sumário executivo

### g.1 O problema

As decisões diplomáticas e humanitárias preventivas são tomadas sobre
informação dispersa, publicada em formatos incompatíveis, muitas vezes
re-reportada em cadeia até perder a origem. O risco não é a falta de dados: é a
**falsa confirmação** — três relatórios aparentemente independentes que, a
montante, são o mesmo relatório. Quando essa informação alimenta decisões sobre
populações em risco, o erro tem custo humano assimétrico.

Simultaneamente, a adoção de IA neste domínio avança sem resposta à questão
constitucional que a APDSI colocou no seu próprio trabalho: **quem decide, e
como se demonstra que decidiu um humano.**

### g.2 A solução

O globalpeace.ai é uma infraestrutura aberta que transforma informação
verificada em compreensão, diálogo e ação preventiva, mantendo as decisões
críticas sob responsabilidade humana. Recolhe sinais, normaliza, avalia
credibilidade, modela eventos e atores, explica riscos e apresenta opções a
instituições — **não decide, não atua, e não substitui as estruturas existentes
de prevenção, mediação e manutenção da paz.**

O pipeline é integralmente auditável:

```
fontes → ingestão → classificação → auditoria (regras) → auditoria (painéis de
agentes) → porta de promoção → revisão humana → agente de direitos humanos →
motor de soluções → publicação de snapshots
```

Correm quatro sistemas de agentes distintos. **Nenhum deles pode verificar
seja o que for.** A verificação é exclusivamente uma decisão humana registada
no *router* de revisão:

1. **Seis mesas continentais × seis lentes analíticas** (crítica de fonte,
   metodologia, contexto regional, corroboração, consistência temporal,
   impacto humanitário). *O resultado de um painel é dúvida, nunca confiança:
   um painel pode despromover um veredito, nunca o pode promover.*
2. **Agente de Direitos Humanos**, com três órgãos — um sistema imunitário
   determinístico (não é um LLM) que acompanha cinco sinais vitais por país; um
   auditor de desenvolvimento que audita os nossos próprios critérios,
   políticas e *commits*; e uma posição pública publicada sem aprovação prévia
   do operador, **com as suas críticas à plataforma publicadas na íntegra**.
3. **Painel de triagem de fontes**, com três lentes e promoção apenas por
   unanimidade e com baixo risco de manipulação.
4. **Motor de soluções**, que propõe abordagens políticas e económicas citando
   os IDs dos eventos de evidência, com atores habilitantes sempre
   institucionais — nunca uma pessoa identificada.

### g.3 Adequação ao objetivo central do prémio *(critério 6.ª a)*

O objetivo do Prémio é reconhecer as melhores práticas de adoção das TIC com
vista a uma sociedade mais digital e a ganhos relevantes para os setores de
atividade e para o cidadão. Este projeto adota tecnologias emergentes —
sistemas agênticos de IA — num domínio onde a sua adoção irresponsável é
perigosa, e demonstra que **é possível usá-las mantendo a responsabilidade
humana estruturalmente irrenunciável**, e não apenas declarada em política.

Essa estrutura não é retórica. Quatro âncoras normativas publicadas são
injetadas no *prompt* de cada agente que prioriza ou ordena, a partir de uma
única fonte de verdade em código (`pipelines/norms.py`):

| Âncora | Fonte | Significado operacional |
|---|---|---|
| Prevenção primeiro | *A New Agenda for Peace* (SGNU, 2023) | Mais cedo, mais perto da comunidade afetada, desescalante > tardio, remoto, reativo |
| Integridade da informação | *Global Digital Compact* (A/RES/79/1) | Apagões e períodos não verificáveis são sinal de risco, nunca ausência de risco |
| Impacto civil primeiro | *DPG Standard*, indicador 9 | Impacto populacional e tensão no sistema de saúde acima de considerações estratégicas, económicas ou reputacionais |
| **As máquinas propõem, os humanos dispõem** | **Carta aberta da APDSI sobre reforma da Carta da ONU (espírito do Art. 86.º-C)** | A saída de um agente é contributo consultivo para uma decisão humana, nunca uma ordenação final de países ou povos |

A quarta âncora é a proposta do **Grupo de Futuros da APDSI** para uma Nova
Carta das Nações Humanas. Não é uma citação de cortesia: está implementada como
restrição executável no comportamento de cada agente de priorização, e o
documento integral está preservado na documentação da plataforma
(`docs/references/apdsi-un-charter-reform.md`). Qualquer agente que ordene ou
enfatize seja o que for tem de conseguir dizer qual das âncoras determinou a
escolha.

### g.4 Caráter inovador e vantagem face a alternativas *(critério 6.ª b)*

Quatro escolhas de arquitetura distinguem este sistema das alternativas
habituais:

**1. A IA produz dúvida, não confiança.** O padrão dominante usa modelos para
atribuir pontuações de credibilidade. Aqui, seis agentes independentes
examinam o mesmo resumo com lentes distintas e só podem levantar objeções; duas
objeções independentes constituem consenso do painel e despromovem o veredito.
Os agentes são instruídos a não fabricar dúvida onde não existe, a não
especular sobre intenções de atores e a nunca ordenar países.

**2. Independência de corroboração derivada do título, não do domínio.** A
corroboração exige um segundo editor originário distinto, no mesmo país, numa
janela de ±7 dias — identificado pela origem do relato e não pelo domínio que o
aloja, de modo que três agências num mesmo repositório contem como três e não
como uma. Resolve diretamente o problema da falsa confirmação.

**3. Promoção que falha fechada.** Um evento só pode ser promovido se um painel
tiver efetivamente corrido e não tiver levantado objeções de consenso. **Sem
painel, não há promoção.** Eventos que nomeiem atores, ou com coordenadas mais
precisas do que o nível de cidade, nunca são publicados automaticamente —
exigem um humano. A promoção por máquina é rotulada como *corroboração
automática*, nunca como verificação humana, e fica registada no mesmo rasto de
decisão apenso e publicamente legível por evento. **As máquinas só podem mover
um evento a partir de `não verificado`; qualquer decisão humana é intocável por
código.**

**4. Origem obscurecida (*dark origin*).** A origem não tem qualquer caminho de
entrada: não há túnel, apenas SSH. Publica *snapshots* estáticos para
armazenamento de objetos e um *worker* de borda serve todas as leituras
públicas. **Os visitantes nunca alcançam a origem**, e uma vulnerabilidade na
API é inalcançável a partir da Internet. O tráfego do mapa base é
intermediado, pelo que o fornecedor de *tiles* nunca vê os visitantes, e os IPs
dos visitantes nunca são armazenados.

A vantagem face às alternativas é verificável e não depende de nos acreditarem:
o repositório é público e a licença é AGPL-3.0, o que impede a captura do
projeto num serviço fechado. Qualquer terceiro pode ler, correr e testar o
sistema sem o nosso envolvimento.

### g.5 O sistema em números

**Saída literal de `python3 scripts/public_metrics.py --markdown`**, executado a
2026-12-07 contra a API pública de produção. Reproduzível por qualquer pessoa:

| Indicador | Valor |
|---|---|
| Snapshot público gerado em | 2026-12-07T17:01:55+00:00 |
| Eventos publicados com rasto de verificação | 170, em 15 países |
| Repartição por estado de verificação | `ai_corroborated` 168, `verified` 1, `partially_verified` 1 |
| Eventos com decisão humana registada | 2 (1,2 % do corpo publicado) |
| Propostas de paz publicadas | 90 abordagens em 15 situações (15 países) |
| Países com sistemas vitais avaliados | 59 |
| Prioridades ativas do Agente de Direitos Humanos | 24 |
| Línguas de origem processadas | inglês 163, francês 7 |
| Tipos de evento | deslocação 108, crise humanitária 36, ataque 21, negociação 5 |
| Visitantes únicos | deliberadamente não medido (IPs nunca armazenados) |

Valores estruturais, que não vivem na API pública mas sim no código e na
documentação indicados:

| Indicador | Valor | Onde está o facto |
|---|---|---|
| Plataforma pública em produção | `https://globalpeace.ai` | VPS único na UE; origem sem qualquer caminho de entrada (`docs/DARK_ORIGIN.md`) |
| Ciclo automático | **4 execuções/dia** em horas UTC fixas (05:00, 12:00, 17:00, 23:00) | `scripts/migrate_origin.sh`; anteriormente 48/dia, reduzido a 2026-12-01 por medição |
| Fontes institucionais integradas | **5** | UN News, ReliefWeb/OIM, UCDP GED, SIPRI, GeoNames (`pipelines/ingest/`) |
| Eventos UCDP georreferenciados integrados | **14 897** | GED 26.1, desde 2025-06-01 |
| Analistas de IA por ciclo | **até 36** | 6 mesas × 6 perspetivas (`pipelines/audit/desks.py`) |
| Sistemas vitais por país | **5** | Segurança civil, estabilidade populacional, segurança alimentar, sistema de saúde, acesso humanitário (`pipelines/hra/vitals.py`) |
| Contributos públicos recebidos e moderados | fila de moderação não pública | Nada é incorporado automaticamente; nenhuma etapa do pipeline lê a tabela de contributos (`docs/GOVERNANCE.md`) |
| Código aberto | AGPL-3.0, `github.com/randorinho/globalpeace` | Repositório público, *releases* condicionados por integração contínua |
| Reconhecimento internacional | *Digital Public Good* **GID0094392** | Submetido a 2026-11-02, em avaliação |

**A linha mais importante desta tabela é a quarta.** Dos 170 eventos
publicados, **168 estão rotulados como corroboração automática e apenas 2 têm
decisão humana registada** — e são esses dois, e só esses, que o sistema afirma
estarem verificados. Um sistema construído para impressionar teria invertido
esta proporção com uma mudança de vocabulário. A rotulagem é literal, é visível
no rasto público de cada evento, e é a razão pela qual a plataforma pode ser
auditada em vez de acreditada.

Duas ausências são igualmente deliberadas. Não medimos visitantes, porque os
IPs nunca são armazenados e o tráfego do mapa base é intermediado para que o
fornecedor de *tiles* não veja os visitantes (`docs/SECURITY.md`); o script
reporta essa ausência explicitamente em vez de a omitir em silêncio. E a fila
de moderação de contributos públicos não é pública, porque uma superfície de
revisão aberta é o maior vetor de manipulação da plataforma e não a alargamos à
frente da política que a governa (`docs/REVIEW_SECURITY_POLICY.md`, ainda em
rascunho).

### g.6 Impacto prático em eficiência e eficácia *(critério 6.ª c)*

**Para a entidade — eficiência operacional medida, não estimada.**

| Indicador | Antes | Depois | Data |
|---|---|---|---|
| Execuções do pipeline por dia | 48 (intervalo de 30 min) | **4** (horas UTC fixas: 05:00, 12:00, 17:00, 23:00) | 2026-12-01 |
| Redução de execuções | — | **−91,7 %**, sem perda de frescura utilizável | 2026-12-01 |
| Teto de chamadas a modelos | sem teto | **120 chamadas/dia UTC**, persistido entre execuções, com re-armação automática às 00:00 UTC | 2026-11 |
| Travões independentes sobre o custo de IA | 0 | **3** (interruptor manual, teto diário, limitação por etapa a 1×/24 h) | 2026-11 |

A redução de 48 para 4 execuções foi uma decisão empírica, não uma poupança
cega: a fonte principal publica cerca de 69 relatórios por dia, em blocos de
horário laboral, enquanto a janela de corroboração que condiciona a publicação
é de ±7 dias. Quarenta e oito execuções diárias não compravam frescura que algo
a jusante conseguisse usar. A cobertura passou a assentar na dimensão da página
— uma recolha de 100 itens cobre cerca de 35 horas contra um intervalo máximo
de 7 — e esse acoplamento está documentado nos dois sítios do código.

**O incidente que originou os controlos, e porque o declaramos.** Entre 1 e 3
de novembro de 2026 a plataforma gastou cerca de **187 USD em dois dias** —
seis mesas de seis agentes de modelo de fronteira a cada 30 minutos, em
permanência. A chave foi revogada e todas as chamadas a modelos passaram a
atravessar um único módulo de salvaguarda. Três propriedades foram consideradas
inegociáveis no desenho dos travões:

- **Degradação, não desligamento.** Quando um travão atua, a ingestão, o motor
  de regras transparente e a publicação continuam; apenas a camada de agentes
  recua. A plataforma nunca fica às escuras por falta de orçamento.
- **Ruidoso, nunca silencioso.** Todo o travão imprime o motivo e o contador.
  Um sistema que deixa de pensar em silêncio é mais perigoso do que um que
  para visivelmente.
- **Falha fechada na publicação.** Como a promoção exige um painel, uma camada
  de agentes desativada significa que *nada de novo é publicado* — não
  significa que se publique sem exame.

**Para o cidadão e para a sociedade.**

- **Bem público digital.** Nomeação ao *Digital Public Goods Standard* (9
  indicadores) submetida a 2026-11-02, referência **GID0094392** — *em
  apreciação*, ainda não aprovada.
- **Acolhimento fiscal** pela Open Collective Europe, aprovado a 2026-11-12.
- **Independência de financiamento** escrita em política: nenhum financiador
  acima de 30 % após a fase inicial, e o financiamento nunca compra influência
  sobre a verificação, os critérios ou as posições do Agente de Direitos
  Humanos.
- **Participação pública que nunca treina nada.** As contribuições do público
  entram numa fila de moderação atrás de *honeypot*, limitação de ritmo, teto
  de dimensão e filtro de dados pessoais. Nada é incorporado automaticamente e
  nenhuma etapa do pipeline lê a tabela de contribuições.
- **Regra de segurança central**, acima de qualquer outra consideração do
  sistema: *se uma informação puder pôr uma pessoa em perigo, a plataforma não
  a pode publicar automaticamente — mesmo quando a informação é verdadeira.*

### g.7 Potencial de replicação *(critério 6.ª d)*

O potencial de replicação é a razão pela qual o projeto existe sob AGPL-3.0.

- **Código e documentação públicos**, com *releases* condicionados por
  integração contínua e rastos de decisão apensos que um terceiro pode
  inspecionar. Os pipelines correm sem serviços externos para teste unitário.
- **Replicável como método, não só como software.** A porta de promoção, a
  regra de corroboração, a doutrina dos painéis e os travões de custo são
  padrões transferíveis para qualquer domínio em que sistemas agênticos
  produzam informação destinada a decisão humana responsável — saúde pública,
  regulação, supervisão financeira, comunicação social.
- **Publicação por condição absoluta e por país, nunca por tabela
  classificativa.** Não produzimos *rankings* de países, o que torna a
  metodologia adotável por instituições que não podem aceitar ordenações
  políticas.
- **Replicação já em curso ao nível da governação**: foi aberto um convite
  formal a parceria universitária (`docs/UNIVERSITY_PARTNERSHIP.md`) que
  entrega publicamente as falhas do sistema e pede critérios de investigação
  formais, com coautoria e atribuição nos critérios adotados — e sem que o
  parceiro adquira poder editorial.

### g.8 Evidências e fundamentação *(critério 6.ª e)*

Todos os números apresentados nesta candidatura têm data de medição e um
ficheiro que os detém no repositório público. A documentação é mantida sob a
regra de que **uma alteração a um ficheiro que detenha um facto atualiza a
documentação no mesmo *commit*** — e um número sem data é tratado como erro.

**A candidatura foi formalizada através do código**, pela mesma via com que
formalizámos as submissões anteriores do projeto — a nomeação a *Digital Public
Good* e o pedido de acolhimento fiscal à Open Collective Europe, ambas
preservadas em `docs/applications/` com o texto tal como foi apresentado. Este
documento não é uma apresentação redigida à parte do sistema: é um ficheiro do
repositório público, sujeito ao mesmo fluxo `dev` → `main` condicionado por
integração contínua que o código de produção, e as suas figuras são geradas por
`scripts/public_metrics.py` contra a API pública. A consequência prática é a
que mais nos interessa submeter ao júri: **se algum número desta candidatura
deixar de ser verdadeiro, deixa de bater certo com um comando que qualquer
pessoa pode correr.** Entendemos que é essa, e não a ausência de erros, a
prática de transformação digital que vale a pena premiar.

Declaramos também, por princípio, o que está fraco. A cobertura é estreita e a
estreiteza é estrutural: **170 eventos em 15 países** a 2026-12-07, contra 59
países com sinais vitais avaliados. Medido a 2026-12-01 contra os 900
relatórios mais recentes da fonte principal, todos os países publicados estão
genuinamente entre os mais reportados — não há falsos positivos — mas uma parte
substancial dos mais reportados estava então em falta, e a cobertura concentra-se
em países-piloto com alimentação dedicada. A hipótese em investigação é que a
regra de corroboração seja estruturalmente enviesada contra conflitos
sub-reportados: exigir um segundo editor independente no mesmo país em ±7 dias
pode ser inalcançável exatamente onde o reporte é mais escasso — ou seja, onde o
alerta precoce mais faz falta.

Na preparação da auditoria de dezembro encontrámos e corrigimos um impasse de
promoção: o seletor de trabalho só recolhia eventos nunca auditados, enquanto os
painéis correm uma vez por 24 horas — pelo que **79 eventos ficaram integral e
permanentemente impublicáveis**, com todos os componentes a reportar saúde
normal. Corrigido a 2026-12-01, sem alterar qualquer critério de promoção; o
corpo publicado mais do que duplicou nos seis dias seguintes.

Declaramo-lo porque é o modo de falha característico dos sistemas agênticos
em etapas: não uma resposta errada, mas uma **falha de vivacidade silenciosa**,
em que tudo está a correr e nada está a produzir. Consideramos que a prática
exemplar que esta candidatura propõe ao júri não é a ausência de falhas — é a
sua publicação verificável, a par da posição crítica de um agente que audita o
próprio operador.

---

## h. Anexo 1 — Declaração de aceitação do Regulamento

A preencher e assinar por Ricardo Andorinho (nome completo, n.º de Cartão de
Cidadão e validade), nos termos do Artigo 17.º do Regulamento.

## i. Anexo 2 — Declaração de autorização de utilização de imagem

A preencher e assinar por Ricardo Andorinho, nos termos do Artigo 14.º do
Regulamento (autorização à APDSI e à Oracle Portugal, por 10 anos, sem
limitação geográfica).

---

### Conformidade com o Regulamento

| Requisito | Artigo | Estado |
|---|---|---|
| Entidade nacional responsável pela implementação | 3.º, n.º 1 | MBU iNtelligence, Lda (NIPC 506988198) |
| Representação por pessoa singular | 3.º, n.º 2 | Ricardo Andorinho, porta-voz |
| Estrutura a)–i) | 4.º, n.º 2 | Cumprida |
| Máximo 5 páginas A4 | 4.º, n.º 3 | A confirmar na conversão para PDF |
| Língua portuguesa | 4.º, n.º 4 | Cumprido |
| Segredo e licitude do tratamento de dados pessoais | 4.º, n.º 5 | A candidatura não recorre a dados pessoais de terceiros; a plataforma não armazena IPs de visitantes e não publica dados pessoais |
| Propriedade intelectual própria e não violação de terceiros | 5.º | Código próprio sob AGPL-3.0; dados de origem republicados com atribuição, nos termos dos respetivos editores |
| Submissão no formulário | 4.º, n.º 1 | `https://pt.surveymonkey.com/r/PremioTD2026` — por submeter |
| Prazo | 10.º | **Termina a 18 de dezembro de 2026** |

---

### Notas de submissão (não fazem parte da candidatura)

- **Incoerência de datas no Regulamento.** O Art. 10.º fecha as candidaturas a
  18 de dezembro de 2026, mas o Art. 11.º fixa a avaliação "até 20 de janeiro
  de **2026**", o Art. 12.º a lista de finalistas a 27 de janeiro de 2026 e o
  Art. 13.º a entrega a 18 de fevereiro de 2026 — todas anteriores ao fecho das
  candidaturas. Presume-se 2027. A confirmar junto de `secretariado@apdsi.pt`
  antes da submissão; não afeta o conteúdo desta candidatura.
- **Por preparar antes de submeter**: Anexo 1 e Anexo 2 assinados (exigem nome
  completo, n.º de Cartão de Cidadão e validade — não ficam no repositório), e
  conversão deste documento para PDF dentro do limite de 5 páginas A4
  (Art. 4.º, n.º 3). A conversão é o único passo que pode exigir corte de
  texto; a ordem de sacrifício preferida é g.1, depois o detalhe das tabelas de
  g.5, nunca g.5 na íntegra nem g.8.
- **Atualizar os números imediatamente antes de submeter**, correndo
  `python3 scripts/public_metrics.py --markdown` e substituindo a primeira
  tabela de g.5. O corpo publicado cresce entre execuções e uma candidatura que
  cita um valor de há duas semanas contradiz a sua própria tese.
- **Vantagem a sublinhar numa eventual fase de pré-seleção (Art. 7.º)**: a
  carta do Grupo de Futuros da APDSI sobre a reforma da Carta da ONU é uma das
  quatro âncoras normativas injetadas em código em cada agente de priorização
  (`pipelines/norms.py`, `docs/references/apdsi-un-charter-reform.md`). É
  doutrina da própria APDSI implementada como restrição executável, e não uma
  citação de circunstância.
- **O que não devemos suavizar se o júri nos consultar (Art. 7.º, n.º 3)**: a
  cobertura estreita (170 eventos, 15 países), o incidente de custo de
  novembro, o impasse de promoção corrigido a 2026-12-01 e a proporção de
  apenas 2 decisões humanas registadas. São declarados em g.5 e g.8 por opção,
  e a coerência entre a candidatura e a resposta a perguntas é, aqui, parte da
  tese.
