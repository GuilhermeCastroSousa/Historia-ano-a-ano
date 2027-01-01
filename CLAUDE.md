# Catálogo de história — instruções de sessão

Cataloga vídeos de história do YouTube numa planilha ordenada pelo período que o
vídeo **trata**, não pela data de publicação. Ordem: 20000 a.C. até hoje, numa
linha do tempo só.

**Leia antes de qualquer coisa:** `protocolo.md` (manual de operação) e
`vocabulario-canonico.md` (listas fechadas de período, região, tema e subtema).
Os dois são a fonte de verdade. Este arquivo não os repete — só cobre o que muda
por você estar rodando com acesso de escrita ao disco.

**O histórico narrativo de cada canal (ciclos, temas introduzidos, fact-checks,
correções, pendências) mora em `canais.json`, campo `observacoes`.** Não repita
esse conteúdo aqui: este arquivo entra em toda requisição da sessão e crescer é
caro. Ao fechar um ciclo ou um canal, escreva o relato completo no `canais.json`
e, aqui, no máximo uma linha se houver uma **armadilha operacional** nova.

---

## Estado: **6388 linhas, 327 por aprovar** (lotes 283-310)

São **29 canais** mais 3 playlists. Cinco estão `em andamento`: Kings and
Generals e os quatro canais novos que sobraram com acervo (Icles Rodrigues,
Extra History, History Matters, The Armchair Historian). Os outros seguem
`encerrado`.

`verificar.py` passa limpo, mas **nada de 283 a 310 foi aprovado** — são 327
linhas destravadas, 218 delas em `revisar`. Rode o `/aprovar` antes de
considerar o catálogo fechado. As paradas estão em `paradas/parada-283-286.md`,
`parada-287-291.md`, `parada-292-295.md` e `parada-296-300.md`; **os lotes 301 a
310 ainda não têm parada** — são 28 linhas e precisam de uma antes da aprovação.

**MATERIAL NOVO ESTÁ EM DIA, e desta vez foi conferido canal por canal.** Em
01/01/2027 a varredura completa dos 29 canais e das 3 playlists achou **19
vídeos novos**, todos catalogados (lotes 302-310): K&G 5, K&G Membros 5,
Thersites 2, HPI 2, e um cada em Magistra Vitae, HistoryMarche, Epic History,
Invicta e ESOTERICA. A reconferência depois deu **0 novos em todos**. Os 4 ids
que o CLAUDE.md listava como pendentes desde 20/12 entraram nos lotes 305, 306,
308 e 309.

O que sobra é **só acervo antigo: 3174 vídeos** — 1009 no Invicta, 998 no Extra
History, 461 no Icles Rodrigues, 345 no History Matters, 252 no Armchair
Historian e 109 no K&G.

**Em 01/01/2027 entraram sete canais novos (lotes 292-300, 190 linhas).** Três
deles já estão esgotados e provados: Premodernist (28 linhas), Fall of
Civilizations (45) e OverSimplified (17). Os outros quatro têm **2056 vídeos de
acervo antigo pendentes** — ver a tabela de canais. Os sete estrearam **35
temas-raiz, 10 subtemas e 2 regiões** (`África` e `Oceania`, já na Lista B), e
expuseram buracos grandes: o catálogo não tinha **Brasil**, **Vietnã**,
**nazismo/Alemanha nazista**, **fascismo italiano**, **pré-história** nem
**história da ciência/tecnologia**. As duas paradas registram o que ficou
pendente de decisão.

**Só há uma frente aberta agora: acervo antigo.** A frente de material novo foi
fechada em 01/01/2027 e conferida por reauditoria. Sobram seis canais com
buraco, todos cobrados da mesma forma — canal em `em andamento` e coleta **sem
corte de data**, nunca `--desde`, que esconde exatamente o que se quer:

| Canal | Pendentes | Lotes aprox. |
|---|---|---|
| Invicta | 1009 | ~41 |
| Extra History | 998 | ~40 |
| Icles Rodrigues (História FM) | 461 | ~19 |
| History Matters | 345 | ~14 |
| The Armchair Historian | 252 | ~11 |
| Kings and Generals | 109 | ~5 |

O K&G é o único com parte do caminho andada (100 de 209 saíram nos lotes
283-286) e o único cujo acervo o humano já mandou atacar.

**A auditoria de `playlist:` quer a chave do `canais.json`, não a flag.** Rodar
`auditar.py --playlist PLxxx` dá `ERRO: '--playlist' não está em canais.json`; o
certo é `auditar.py playlist:PLxxx`. Foi assim que as três playlists ficaram de
fora da varredura de 01/01 na primeira passada.

**E `auditar.py` não sabe de `--incluir-exclusivos`.** Na playlist de membros do
K&G ele reportou `0 novos` e `5 exclusivo` entre os descartáveis — mas vídeo de
membro ENTRA neste catálogo. Os 5 eram material novo de verdade e viraram o lote
310. Em playlist de membros, leia a contagem de `exclusivo`, não a de `novos`.

**A cota diária da YouTube Data API acaba, e acabou em 20/12** no meio da rodada,
depois de ~90 chamadas. O `coletar.py` morre com "cota diária da API esgotada" e
ela reseta à meia-noite no horário do Pacífico. Um lote do acervo antigo do K&G
custa ~38 chamadas, porque percorre 1800 vídeos do uploads para achar 25
desconhecidos — então dá para uns dois por dia, não mais.

O `/aprovar` dos lotes 268-281 rodou em 13/12/2026 sobre as 41 linhas da revisita
de material novo: travou todas, levou a Lista C de 493 para **495 temas-raiz**
(1117 pares de subtema) sem precisar de termo novo na Lista B, e aplicou **uma
correção antes da trava** — `nGJ_ceyHuBw` ("The Brutal Reality of Charlemagne's
Rule") caiu de `alta` para `média`, porque a faixa 768-814 não tem nenhuma data
na evidência e ainda diverge das 4 linhas irmãs do subtema, que param em 800.
Os dossiês estão em `paradas/parada-268-271.md`, `parada-272-275.md` e
`parada-276-281.md`.

O `/aprovar` dos lotes 250-267 rodou em 03/12/2026 sobre as 450 linhas do acervo
de membro do K&G: travou todas, incorporou **13 termos novos** à Lista C (482 →
492 temas-raiz, 1112 subtemas) e aplicou **uma correção antes da trava** —
`frbQr9L4TrA` ("Risorgimento #5 - Colonization of Africa") estava em
`Risorgimento` com faixa 1882-1912, e o Risorgimento acaba em 1871; foi para o
tema-raiz novo `Colonialismo italiano`, que o catálogo não tinha.

As cinco paradas estão em `paradas/parada-250-253.md` até `parada-266-267.md`, e
o relato completo do canal no `canais.json` — 8 mil caracteres com as armadilhas,
o acesso antecipado e as cinco linhas em que o **assunto** pode estar errado.
O K&G público tem 4 vídeos novos e 209 antigos pendentes (ver Ressalvas).

| Canal | Lotes | Chave / comando de reabertura |
|---|---|---|
| Kings and Generals | 0-76, 232-233, 268, 283-287 | `@KingsandGenerals` |
| Thersites the Historian | 40-75, 234-235, 269, 282, 288 | `@ThersitestheHistorian` — **esgotado de verdade** |
| Ancient Americas | 77-78, 236, 289 | `@AncientAmericas` |
| Historia Civilis | 79-82 | `@HistoriaCivilis` |
| Cambrian Chronicles | 83-84, 237 | `@CambrianChronicles` |
| The History of Rome (Mike Duncan) | 85-86 | `--playlist PLe1Vkrjzhwzq1an-AHk4lljmnkiUN2WUe` |
| The History of Byzantium Podcast | 87-102, 238 | `@TheHistoryofByzantiumPodcast` |
| SandRhoman History | 103-109, 239, 273, 290 | `@SandRhomanHistory` |
| The Shogunate | 110-121, 240, 274, 291 | `@theshogunate` |
| The Histories | 122, 241 | `@TheHistoriesYT` |
| GatesOfKilikien | 123-124, 242 | `@gatesofkilikien` |
| Revolutions (Mike Duncan) | 125-138 | `--playlist PLIjP3HEQ0F-8B6x_9l4bJef2q4hFvb9s0` |
| Magistra Vitae | 139-140, 231, 243 | `@MagistraVitae` |
| Ryan M Reeves | 141-148, 244 | `@ryanreevesm` |
| HistoryMarche | 149-158, 245 | `@historymarche` |
| History with Cy | 159-167, 246 | `@historywithcy` |
| Epic History | 168-171 | `@EpichistoryTv` |
| Invicta | 172-183, 247 | `@invictahistory` |
| History of Philosophy Without Any Gaps | 184-214, 248 | `@HistoryofPhilosophywithoutGaps` |
| ESOTERICA | 215-230, 249 | `@TheEsotericaChannel` |
| Kings and Generals (Membros) | 250-267, 281 | `--playlist PLaBYW76inbX7ohi5Dz_U5d8inHnC8jsSS --incluir-exclusivos` |
| Icles Rodrigues (História FM) | 292 | `@icles.rodrigues` — **461 antigos pendentes** |
| Extra History | 293 | `@extrahistory` — **998 antigos pendentes** |
| History Matters | 294 | `@HistoryMatters` — **345 antigos pendentes** |
| Premodernist | 295, 299 | `@premodernist_history` — **esgotado e provado** |
| Fall of Civilizations | 296, 300 | `@FallofCivilizations` — **esgotado e provado** |
| The Armchair Historian | 297 | `@TheArmchairHistorian` — **252 antigos pendentes** |
| OverSimplified | 298 | `@OverSimplified` — **esgotado e provado** |
| David Crowther (The History of England) | 301 | `@historyofengland` — **esgotado e provado** |

Os lotes **302 a 310** são a varredura de material novo de 01/01/2027, um lote
por canal que tinha publicado desde o corte anterior: K&G 302, Thersites 303,
Magistra Vitae 304, HistoryMarche 305, Epic History 306, Invicta 307, HPI 308,
ESOTERICA 309, K&G Membros 310.

Os lotes de 268 a 281 são a revisita de 13/12/2026 — um lote por canal que tinha
material novo, na ordem: K&G 268, Thersites 269, Invicta 270, HPI 271, ESOTERICA
272, SandRhoman 273, Shogunate 274, Cambrian 275, Byzantium 276, The Histories
277, HistoryMarche 278, History with Cy 279, Epic History 280, K&G Membros 281.

Detalhe de cada canal — séries longas, buracos de lote, temas introduzidos,
correções de aprovação, o relato da reabertura — em `canais.json`.

## Reabertura de 17/11/2026: lotes 232-249, 152 linhas

Os vinte canais foram reabertos **só para o que publicaram desde a última
coleta**, com `coletar.py --desde`. Todos verificados em dia depois (varredura
completa do uploads, zero pendente). Quatro não tinham nada catalogável:
Historia Civilis, The History of Rome, Revolutions e Epic History (este
publicou 39 vídeos, todos Short ou live).

Os dossiês das cinco paradas estão em `paradas/parada-NNN-NNN.md` — um por
rodada de quatro lotes, com vocabulário novo, fact-check e as cinco linhas
sorteadas. **`/aprovar` rodou em 17/11/2026 sobre os 18 lotes de uma vez:** as
152 linhas estão travadas, a Lista C foi regenerada (515 → 525 temas-raiz, 10
novos) e seis correções foram aplicadas antes da trava — três de faixa apontadas
pelo fact-check (`HARdgJjiR7s` Povo Romani 1000 → 500; `t6VFz7kXiLc` Reino de
Kent 455 → 449; `OUJAl2VK1pw` Safo 630 → 612 a.C.) e três de tema, com
autorização explícita para sobrescrever célula travada (as resenhas de precisão
histórica saíram de `Resenhas de ficção` para `História na cultura popular >
Cinema`).

As pendências que **não** foram aplicadas estão no `vocabulario-canonico.md`,
"Sobreposições ainda por resolver" — sete sobreposições de vocabulário, todas
dependendo de sobrescrever linha travada de ciclo anterior ou de reclassificar
linha antiga.

## Ressalvas ainda abertas

- **Dois canais foram marcados `encerrado` sem estarem esgotados, e o acervo
  antigo deles segue fora do catálogo:** Invicta (**1009** vídeos catalogáveis
  de 2013-2019 nunca coletados) e Kings and Generals (**209**, de 2017-2019 —
  auditado de novo em 28/11/2026; o número antigo aqui era 204). A mesma
  auditoria achou **4 vídeos novos** do K&G, publicados depois do corte de
  17/11/2026, então esse canal **não está mais em dia** (os outros 19 não foram
  reconferidos nessa passada).
  **Atualizado em 20/12/2026:** os lotes 283-286 tiraram **100 dos 209** do K&G,
  então **sobram 1119: 1009 no Invicta e 110 no K&G** (a conta previa 109; a
  auditoria diz 110, e a linha de diferença não foi investigada). O buraco do
  Thersites já tinha sido fechado no lote 282.
  **Atualizado em 01/01/2027: material novo VOLTOU a estar em dia**, e desta vez
  com reauditoria provando. A varredura dos 29 canais e das 3 playlists achou 19
  novos, todos catalogados nos lotes 302-310, e a reconferência deu 0 em todos.
  A lição anterior continua valendo: **uma semana basta para o "em dia" vencer**
  — entre 13/12 e 20/12 apareceram 12 vídeos, e entre 20/12 e 01/01 outros 19.
  Conferir material novo é barato (a varredura inteira custou ~250 chamadas de
  cota) e deve ser rotina, não exceção.
- **Para coletar acervo ANTIGO, não use `encerrado` nem `--desde`** — os dois
  escondem exatamente o que você quer. O `status: encerrado` para a varredura na
  primeira página inteiramente conhecida, e o `--desde` encerra quando aparece
  página só com vídeos anteriores ao corte. O caminho é pôr o canal em
  `em andamento` e rodar `coletar.py @Handle` **sem corte de data**: aí ele
  percorre o uploads inteiro. Foi assim que os 3 do Thersites entraram em
  13/12/2026 — 967 vídeos em 24 chamadas, 3 aprovados —, e o `auditar.py` depois
  deu **0 desconhecidos, 0 novos, 0 antigos**, que é o primeiro esgotamento
  provado sem circularidade deste canal.
  Conferido por título: não são reupload. A causa é estrutural — ver a armadilha
  "esgotamento que se auto-confirma" no `protocolo.md`. Os outros 18 canais
  foram auditados com varredura completa e estão íntegros. Reabrir esse acervo é
  decisão pendente do humano: são ~41 lotes só no Invicta.
- **A proposta de fusão de temas (`merge-temas-proposta.md`) está aplicada,
  menos a camada B.** Em 26/11/2026 entraram **A1** (17 fusões), **R** (6
  renomeações), **A3** (26), metade da **A2** e o tema-raiz novo **`Roma
  antiga`** (69 linhas, a resposta ao que travou a camada B): **525 → 482
  temas-raiz**, 321 linhas em três passadas, e o tema passou a bater com a
  planilha que o humano ordenou à mão em 254/290 (88%), contra 50% antes. Cada
  passada tem seu JSON em `merges/`, com a autorização citada e o que ficou de
  fora. O que não entrou: `Vida urbana` → `Império Hitita` (transversal —
  Quioto e Alexandria iriam para um tema de 2 linhas sobre hititas) e os dois
  itens samurai da camada B (o destino eram 41 resenhas de videogame). A lista
  de trabalho **C** da proposta é inventário, nunca foi proposta.
- **A `REGIAO_POR_TEMA` do `ordenar.py` vence a coluna `Região` sempre**, e em
  26/11/2026 19 entradas estavam usando isso para atropelar uma Região escolhida
  episódio por episódio (290 linhas: a campanha de Alexandre na Grécia, os
  Bálcãs otomanos na Anatólia, Dürer na Itália). Saíram. Rode o
  `conferir_regiao.py` antes de acrescentar entrada nova — e decida por ablação
  de **uma em uma**: o pacote das 23 media pior e teria mandado reverter as 19
  que estavam certas. Quatro voltaram, `Pré-Socráticos` entre elas, porque a
  ordem dele quer a escola num bloco só mesmo com os jônios na Anatólia. Ver a
  armadilha "entrada de tema que virou padrão" no `protocolo.md`.
- **Escolher entre tema-raiz neutro e tema-raiz de fase** (`Roma antiga` ×
  `República Romana`) segue a regra em `vocabulario-canonico.md`, seção
  "Tema-raiz: a civilização ou uma fase dela?". Não crie neutro novo por
  simetria — ver a armadilha "padrão de aspecto" no `protocolo.md`.
- **`Américas` é termo novo da Lista B** (62 termos), de 27/11/2026: use para
  história de cultivo e de prática que atravessa o continente (batata, milho,
  chocolate, manejo do fogo). **O sítio de origem é âncora, não recorte** — essa
  regra também tirou "The Origins of War" de `Sudão` e três panoramas de técnica
  militar de `Mediterrâneo`. Não ponha `Américas` na `REGIAO_POR_TEMA`: a
  referência diz `América do Norte` em 6 das 12 linhas de `Povos indígenas das
  Américas`. Ver a armadilha "o sítio âncora não é o recorte" no `protocolo.md`.
- **Depois de fundir ou renomear tema, rode o `conferir_regiao.py` e leia o
  balde "SEM LINHA".** A camada R renomeou `Línguas indo-europeias` para
  `Línguas` e a entrada de região ficou apontando para o nome morto: `Eurásia`
  virou região inalcançável e 2 linhas caíram em `Global`, calado. O conserto é
  pôr o nome antigo no `Subtema` vazio — a regra que o `aplicar_merge.py` já
  aplica nas fusões e não aplica nas renomeações.
- **`Levante` é termo novo da Lista B** (de 26/11/2026): use para
  Canaã, Fenícia levantina, Ugarit e Filisteia. `Judeia` segue para o que é
  especificamente judaico e `Oriente Médio` para Mesopotâmia. Entrou porque
  `Oriente Médio` não distinguia Canaã de Mesopotâmia e a `PONTE_REGIAO` do
  `ordenar.py` só sabia apontar para Mesopotâmia — 18 linhas foram
  reclassificadas. Ver a armadilha "fundir um tema geográfico dentro de um
  tema temático" no `protocolo.md`.
- **As quatro pendências do `/aprovar` foram decididas em 06/12/2026** — duas
  aplicadas, duas mantidas com motivo escrito, todas em
  `vocabulario-canonico.md`, "Sobreposições ainda por resolver". **Saíram** da
  `REGIAO_POR_TEMA` as entradas `Guerra do Peloponeso` e `Guerras Médicas`: a
  ablação uma em uma deu zero mudança de posição, zero acerto de região e zero em
  pares, só +4 trechos contíguos — rótulo, não ordem. **Entrou** o tema-raiz
  `Império Gupta`, que tirou 2 linhas travadas de dentro de `Civilização do Vale
  do Indo` (ver a armadilha "fundir um tema dentro de outro pode criar um
  tema-pai anacrônico" no `protocolo.md`). **Ficaram como estão**, com o motivo
  registrado: os três temas de pirataria (um transversal mais dois de época
  fechada, que é o arranjo que o catálogo já usa) e as pontas de faixa do `Subak`
  e dos `Copts` (esticar seria inferência, e os dois vídeos não têm descrição).
- **A Lista C do `vocabulario-canonico.md` não cobre os lotes 107-109**
  (SandRhoman History). Antes de propor um tema que pode já existir, confira o
  `observacoes` desse canal em `canais.json`.
- **Das três pendências que o portão barrava, duas foram fechadas em
  26/11/2026 e uma fica.** `xDV0UEgmEbQ` (HPI 60, lote 200) saiu de
  `Extra`/`n/a` para `Panorama (973 - 1860)`/`média`, pela convenção de que
  conteúdo conceitual sem evento datável entra pela faixa ampla do conceito —
  a recepção vai de al-Bīrūnī (973-1048) a Schopenhauer; o rótulo é o que a
  escada calcula. A compilação "Hannibal PARTS 18-20" (`OtqFPmkBiqI`, lote
  151) teve a faixa **conferida e mantida**: a suspeita era o início estar um
  ano adiantado, e o próprio catálogo resolve — a Parte 18 é a Batalha de
  Cumae e o título dela diz 215 a.C., e a compilação anterior, PARTS 14-17,
  fecha em 215. **Fica `TbVfFq16gK8`** (HistoryMarche, Basílio II Part 7, lote
  152): a dúvida é se o vídeo trata da batalha certa, e isso não se resolve com
  a evidência permitida — a descrição é só bibliografia, o título não tem data
  e o projeto não usa transcrição. A linha já está honesta, com `chute` e nota.
  Não é mais o portão que barra; é a falta de evidência.
- **Corrigir linha travada é possível, e já foi feito duas vezes.** Na aprovação
  dos lotes 232-249, três linhas `Extra` (que nascem travadas por design)
  tiveram Tema e Subtema corrigidos com autorização explícita do humano. Em
  26/11/2026, a aplicação das camadas A1 e R da proposta de fusão de temas
  mexeu em **155 linhas**, a maioria travada de ciclos antigos, sob a
  autorização por escrito que abriu a reorganização ("todo o catálogo está
  destravado para esta revisão"). Nos dois casos o caminho foi o mesmo. O
  `verificar.py` acusa "linhas TRAVADAS alteradas" de qualquer jeito — ele
  compara valores, não motivos. O caminho é a checagem manual que o
  `protocolo.md` descreve: comparar a planilha nova com o backup e confirmar que
  **a única linha travada com qualquer diferença é exatamente a autorizada, e só
  nas células que deveriam mudar**. Só depois disso a falha do portão vale como
  falso-positivo esperado. Sem essa checagem, registre como pendente.
- **Pendências de vocabulário não bloqueantes** (sobreposições, nomes parecidos,
  clusters a consolidar) estão em `vocabulario-canonico.md`, "Sobreposições ainda
  por resolver". Não travam lote nenhum. **Triadas em 26/11/2026:** duas que
  tinham resposta por regra já escrita foram resolvidas (Heródoto saiu de
  `Extra`; a linha antiga do Skanderbeg ganhou o subtema que a nova já tinha).
  Depois, a colisão `Guerra Civil Espanhola` (tema-raiz × subtema) também foi
  resolvida: a linha antiga foi para `Guerra Civil Espanhola > Prelúdio da
  Segunda Guerra`, pelo mesmo princípio da correção dos lotes 234-235 — **o
  assunto decide o tema, não a embalagem do canal**. O resto ficou com o motivo
  anotado: a Parte 1 dos Estados Combatentes está em confiança `alta` e
  encurtar a faixa seria sobrescrever evidência com palpite; `Espanha` como
  termo de região não mudaria nada na v3, porque a Lista G colapsa a península
  em `Hispânia`.
  **"A linha está travada" não é mais motivo para não corrigir** — o
  `conferir_travadas.py` cobre isso.

## Convenções que valem para qualquer canal

- **Live não entra**, mesma regra dos Shorts. O `coletar.py` filtra pela parte
  `liveStreamingDetails` da API — nunca `snippet.liveBroadcastContent` nem
  heurística de duração/título. Descoberto tarde no Thersites the Historian (202
  linhas de live entraram nos lotes 40-56; os buracos são permanentes).
- **Vídeo de membro/apoiador entra, com `--incluir-exclusivos`.** A API oficial
  devolve metadado completo deles (o `privacyStatus` é `public`), então não há
  contorno nenhum — mas o uploads **não** os serve: eles vivem em playlist
  própria do canal. No K&G é a `Members-only videos`
  (`PLaBYW76inbX7ohi5Dz_U5d8inHnC8jsSS`), 451 itens, que fecha a conta de
  `statistics.videoCount` 2312 contra 1851 no uploads. Sem a bandeira, coletar
  essa playlist manda **433 ids para `descartados.txt`**, e id em descartados é
  barrado pelo `verificar.py`: o bloqueio seria permanente. A bandeira desliga
  só o `RE_EXCLUSIVO`; trailer, teaser, Short e live continuam fora.
- **A biblioteca de membros é, em parte, ACESSO ANTECIPADO — e o duplicado foi
  aceito de propósito.** Provado em 28/11/2026: membro `Eastern Front #0.4 Rise
  of Hitler` (13/03/2025) é o público `Prelude #4` (29/04/2025, lote 6); as 4
  partes de `Fall of Sparta` (jan-mar/2024) são o compilado público de 1h47 do
  lote 10. O humano decidiu **deixar duplicado mesmo se estiver nos dois** —
  então não barre nada: anote a gêmea em `notas` e siga.
  **A gêmea É parcialmente detectável, e o `conferir_duplicata.py` faz isso.**
  Eu havia escrito aqui que o público reescreve o título e que portanto não dava
  para ver — errado pela metade. Muitas vezes o público **mantém** o título do
  episódio de membro e só acrescenta sufixo (`Eastern Front #5: Red Army on the
  Run` → `Red Army on the Run - Operation Barbarossa Continues`, 19 dias) ou
  **reordena** mantendo o miolo (`Peloponnesian War #3 - Battle of Pylos 425 BC`
  → `Battle of Pylos 425 BC - Peloponnesian War #3 History 4K`, 159 dias). O que
  falha é casar por similaridade da string inteira (85% achou zero); o que
  funciona é **substring do miolo** — título sem rótulo e sem numeração de série.
  Pegou ~10 pares reais em 453 vídeos, com intervalo de 19 a 556 dias. Continua
  sem pegar os de título realmente reescrito (`#0.2 Soviet Military in the
  1920s` → `Rise of the Red Army`). Miolo curto dá falso-positivo (`The War
  Begins` casa com `Caesar's Civil War: The War Begins 49BC`), então confira cada
  par. Onde comprovadamente não duplica: `Pacific War` de membro é `#88`-`#199`
  e o catálogo público tem `#0`-`#87`, zero em comum.
- **Série semana-a-semana do K&G: o canal publica cada episódio exatamente 84
  anos depois da semana que trata.** Conferido na série pública (Barbarossa
  publicado em 24/06/2025 para 22/06/1941) e no conteúdo (`Eastern Front #77 -
  Uranus` saiu em 16/11/2026; a Operação Urano começou em 19/11/1942). É a única
  âncora de data decente nesses vídeos, porque eles **não têm tag nenhuma, não
  têm capítulo e a descrição vira "Previous episode:"** depois de limpar os
  links. Use a convenção para o `Mês` e deixe `alta` só quando o título nomear
  um evento datável por fora. **Três limites, todos achados na prática:** quando
  o título nomeia um evento, o evento decide o mês e não a semana da convenção
  (o bombardeio de Sebastopol e os bolsões de Viazma-Briansk atravessam a virada
  do mês); os primeiros episódios de uma série saem **adiantados** em relação ao
  aniversário (o `Barbarossa Week 1` saiu em maio de 2025 para a semana de
  22-28/06/1941, e aí a data vem do título); e **a convenção não vale para toda
  série numerada** — a `Pacific War` chegou ao fim da guerra e comprimiu o
  calendário, então os episódios #184-#199 saíram em 2025 tratando de 1945.
- **Olhe uma amostra crua antes de classificar 25 linhas de um canal novo.** Os
  filtros que bastam para um canal podem deixar passar metade de outro.
- **Conteúdo biográfico/conceitual sem evento datável vai para a linha do tempo**
  (vida inteira do pensador, ou faixa ampla do conceito cross-era), nunca
  `Extra`/`Aleatório` por padrão — só administrivia real do canal vira
  `Avisos do canal`. Fixado com o humano nos canais de filosofia e esoterismo;
  ver `protocolo.md`. **Atenção ao nome:** até 13/12/2026 esta linha dizia
  "`Extra > Avisos do canal`", e isso está errado — `Avisos do canal` é
  **tema-raiz**, não subtema de `Extra`. São 93 linhas, todas em Região `Global`
  e Ano `*`. O Século/Período é **misto: 63 `Extra` e 30 `Aleatório`**. Antes de
  classificar, olhe a planilha: `Historiografia` com Ano `*` é `Extra` nas 249
  linhas, `Cultura de internet` é `Aleatório` nas 2, e `Jogos de estratégia` é
  `Aleatório` nas 50. Não há regra geral — há precedente por tema.
- **O `coletar.py` tira o número do próximo lote da PLANILHA, não do disco.**
  Então não dá para encadear coletas de vários canais numa tacada: o segundo
  `coletar.py` morre com "lote-NNN.md já existe no disco mas seria o próximo lote
  (NNN) pela planilha". O ciclo é mesmo um de cada vez — coletar, classificar,
  gravar, coletar o próximo. Descoberto na revisita de 13/12/2026, ao tentar
  coletar os 14 canais de uma vez.
- **Reupload é comum** (mesmo título/número, `video_id` diferente) e não é bug de
  dedup — visto no Byzantium, Revolutions, Shogunate, Ryan M Reeves, Magistra
  Vitae. Reavalie a faixa de forma independente, não copie a do par.

## Como adotar ou reabrir um canal

```
python coletar.py @Handle
```
Registra o canal em `canais.json` sozinho na primeira coleta. Para playlist:
`python coletar.py --playlist ID --nome "..."` (o `--nome` só na adoção). Em
revisita, lote parcial — às vezes de 1 vídeo — é o esperado.

**Em revisita de canal encerrado, use `--desde AAAA-MM-DD`** com a
`ultima_coleta` que o canal tinha *antes* desta rodada:

```
python coletar.py @Handle --desde 2026-07-31
```

Sem isso, a parada antecipada que `status: encerrado` liga para na primeira
página inteiramente conhecida — e depois do primeiro lote de uma revisita essa
página fica toda conhecida, escondendo os vídeos novos das páginas seguintes.
Foi o que travou o lote 233. O corte por data desliga essa parada e, em troca,
encerra a varredura quando aparece uma página só com vídeos anteriores ao corte,
então um acervo antigo nunca coletado não entra de carona nem vai para
`descartados.txt`.

**Vídeo avulso** (comando `/video`): `python coletar.py --video ID_OU_LINK
--canal @Handle`. A chave tem que já existir em `canais.json` — vídeo de canal
novo não passa por aqui, adote o canal primeiro.

**No PowerShell, use aspas no handle** (`"@Handle"`): sem elas, `@` vira operador
de splatting e o argumento some, caindo no `CANAL` hardcoded do script.

**Cuidado ao rodar `coletar.py` sem argumento:** a constante `CANAL` no topo do
script é hardcoded e **não acompanha** o canal `em andamento` do `canais.json` —
hoje ainda aponta para `@AncientAmericas` (lote 77). Rodar sem handle explícito
coleta do canal errado.

`catalogados.txt` e `descartados.txt` são compartilhados de propósito —
indexados por `video_id`, único no YouTube inteiro — e a numeração de lote é
única entre todos os canais, para o catálogo continuar sendo uma linha do tempo
só. A coluna `Canal` da planilha é a chave de agrupamento; o nome tem que bater
exatamente com a chave `nome` de `canais.json`.

---

## O loop (para um canal novo)

```
python coletar.py                      # gera lote-NN.md
                                       # classificar as 25 linhas
python gravar.py classificacao.json lote-NN.md
python verificar.py --anterior backups/playlist-AAAA-MM-DD.xlsx
                                       # só salvar se sair 0
python exportar_csv.py                 # espelho .csv, depois de gravar
python ordenar.py --gravar             # regera a v3, a ordem de exibição
```

## Duas camadas: v2 é o dado, v3 é o produto

A **v2** (`playlist-historia-v2.xlsx`) é a fonte de verdade, ordenada por
`ano_inicio`, com as invariantes do `verificar.py`. A **v3**
(`playlist-historia-v3.xlsx`) é **derivada** dela pelo `ordenar.py` e ordenada
para quem assiste em sequência: agrupa por civilização enquanto as datas são
largas, vira cronologia única em 500 a.C., e dentro de cada bloco o Panorama
abre, os Eventos vêm por data e o Temático fecha.

**Classifique na v2, sempre.** Nada se decide na v3 e nada se lê dela para
decidir dado. Ajuste manual de posição na v3 é perdido na próxima execução —
se uma linha caiu no lugar errado, conserte a coluna que a põe lá (`Tema`,
`Região`, ou a regra de `tipo`), não a posição.

As colunas novas da v3 (`ordem`, `era`, `tipo`, `regiao_historica`) são todas
derivadas. O modelo está nas Listas E, F e G do `vocabulario-canonico.md`; a
medição contra a planilha que o humano ordenou à mão está no `protocolo.md`,
seção "Duas camadas".

**`gravar.py` é o jeito de gravar um lote.** Recebe um JSON com os quatro campos
decididos por linha (`Ano`, `Regiao`, `Tema`, `Subtema`, mais `confianca`,
`status`, `notas`) e cuida do resto: calcula `Século/Período` pela escada,
`ano_inicio`/`ano_fim` pelo parser, monta o `Link`, puxa `Canal`/`Título`/
`publicado`/`lote` do próprio `lote-NN.md`, confere que o conjunto de ids bate
com o arquivo de lote, e **reordena a planilha inteira pela chave completa**
(`ano_inicio`, `ano_fim`, `Mês`, `Dias`). Ele existe porque o `protocolo.md`
registra o mesmo bug de ordenação três vezes — lotes 81, 85 e 171 —, sempre num
script de gravação escrito na hora. Não escreva outro.

**`exportar_csv.py` roda sempre que a planilha muda**, logo depois do
`verificar.py` passar. O `.csv` é derivado — o `.xlsx` é que manda. Ele existe
porque o Git não consegue mostrar diferença dentro de um arquivo binário: sem o
espelho, o histórico do repositório vira uma sequência de "binary files differ"
e ninguém consegue ver quais linhas entraram em cada lote. Nunca editar o `.csv`
à mão.

## Ferramentas, além do loop

| Script | Para que | Quando |
|---|---|---|
| `gravar.py` | grava o lote na v2 e reordena pela chave completa | todo lote |
| `ordenar.py` | deriva a v3, a ordem de exibição, com seu próprio portão | depois de gravar |
| `conferir_ordem.py` | mede a ordem gerada contra uma planilha ordenada à mão | ao mexer no modelo |
| `consultar.py` | procura um termo em Tema, Subtema e Título **na planilha** | antes de propor termo novo |
| `amostra.py` | sorteia as 5 linhas da parada, semente fixa pelos lotes | toda parada |
| `auditar.py` | varre o uploads inteiro e acha buraco de cobertura | antes de encerrar; depois de revisita |
| `exportar_csv.py` | espelho `.csv` | depois de gravar |
| `aplicar_merge.py` | aplica uma camada aprovada de `merge-temas-proposta.md` (JSON em `merges/`) | só com aprovação por escrito |
| `conferir_travadas.py` | confere que só as linhas e células autorizadas mudaram | sempre que mexer em linha travada |
| `conferir_regiao.py` | reparte a `REGIAO_POR_TEMA` em portadoras, redundantes e candidatas | ao mexer no modelo; depois de fundir temas |
| `conferir_duplicata.py` | acha a gêmea pública de um vídeo de membro (substring do miolo do título) | ao catalogar acervo de membro |
| `regerar_lista_c.py` | reescreve a tabela da Lista C no `vocabulario-canonico.md` a partir da planilha | todo `/aprovar` |

Nenhum deles escreve na planilha, menos o `gravar.py` e o `aplicar_merge.py`
(este só com aprovação por escrito, e seguido do `conferir_travadas.py`). O
`regerar_lista_c.py` escreve no `vocabulario-canonico.md`, só na tabela da Lista
C. O `auditar.py` não
escreve em arquivo nenhum — nem em `catalogados.txt`, nem em `descartados.txt`.

**O `regerar_lista_c.py` só existe no repo desde 06/12/2026.** Antes ele vivia no
temp do sistema e foi apagado por limpeza de rotina, no meio de um `/aprovar` —
tive que reescrevê-lo. Ferramenta que o loop usa mora no repo. Ele imprime as
contagens de subtema dos **dois** jeitos (pares tema+subtema, e nomes distintos)
porque o documento usa a de pares: imprimir só uma faz a próxima pessoa ler uma
regressão que não existe.

A cada quatro lotes, uma parada: validação de vocabulário, fact-check por amostra
e **cinco linhas sorteadas apresentadas ao humano** com a evidência ao lado.
Essa amostra não é opcional. É o único ponto em que alguém de fora olha o que foi
produzido — sem ela, quem classifica, valida e aprova é a mesma parte.

---

## Regras que só existem porque há escrita em disco

**Nunca leia, imprima ou copie `chave.txt`.** É a chave da YouTube Data API. Ela
já vazou uma vez neste projeto. Não precisa dela para classificar: o `coletar.py`
a lê sozinho. Se aparecer em algum output, avise e pare.

**Backup antes de gravar, sempre.**
```
copy playlist-historia-v2.xlsx backups\playlist-AAAA-MM-DD-HHMM.xlsx
```
Antes, a planilha antiga sobrevivia porque a nova chegava por download. Com
escrita direta isso acabou. Sem backup não há como o `verificar.py` conferir
linhas travadas, nem como voltar atrás.

**`verificar.py` é um portão, não um relatório.** Saiu 1, não salva. Ele checa
`video_id` único e preenchido, colisão com `descartados.txt`, campos
obrigatórios, link batendo com o id, `Século/Período` igual ao que a escada
calcula, ordenação, forma dos Extras, coerência confiança/status e linhas
travadas intactas.

**Apagar linha exige mandar o id para `descartados.txt`** no mesmo commit. Id
que some do catálogo sem ir para os descartados volta a ser coletado como novo.

**Não edite `catalogados.txt` à mão.** O `coletar.py` grava nele sozinho. É o que
permite a planilha local ficar desatualizada sem gerar recoleta silenciosa.

---

## O que decidir e o que não decidir

Decida quatro campos: `Ano`, `Região`, `Tema`, `Subtema`. Mês e dias só quando o
vídeo trata de período curto e determinado.

Não decida: `Século/Período` sai da escada da Lista A pelo ponto médio, nunca no
olho. `ano_inicio`/`ano_fim` saem do parser. `publicado`, `video_id` e `lote` vêm
do arquivo de lote.

**Termo novo:** um search rápido para conferir a forma padrão em português,
preencher a célula com a sugestão marcada `revisar`, seguir em frente. A lista
completa sai na parada do quarto lote — não pare a rodada por causa disso. Antes
de propor tema-raiz novo, procure sinônimos e traduções alternativas na Lista C
**inteira**, não só no ciclo em andamento: já houve duplicata dos dois jeitos.
**E não filtre a busca pelo canal.** Em 13/12/2026 criei `Galloglasses` tendo
`Galloglass` no catálogo desde o lote 105, porque procurei só nas linhas do canal
que estava classificando — e a linha antiga era de outro canal. Singular contra
plural não é o único risco: o `consultar.py` existe justamente para varrer Tema,
Subtema e Título da planilha inteira.

**Só erro crítico interrompe.** A lista está no `protocolo.md`, seção "Rotina de
quatro lotes". Fora dela, acumula.

---

## Armadilhas com histórico neste projeto

Estão detalhadas no `protocolo.md`. As que mais reincidiram:

- **Descrição e tags recicladas entre episódios.** Canais repetem o mesmo bloco.
  Já apareceram tags de Vicksburg/1863 num vídeo de Atlanta/1864. **Capítulos
  ganham de tags e de descrição sempre que houver conflito.** Cuidado também com
  número real citado no bloco "Related Videos:", que descreve *outro* vídeo.
  **O limite disso é o The Armchair Historian** (lote 297): 15 de 25 vídeos com a
  mesma descrição de patrocínio, e as tags são um bloco fixo que diz `the second
  world war` em **todos** eles — inclusive no do Genocídio de Ruanda e no da
  Batalha de Hemmingstedt. Num canal assim, tag não é evidência: sobra o título.
- **Desalinhamento de tupla ao montar linhas em lote.** Já custou 14 linhas sem
  `publicado`/`Título`, e mais 3 linhas apagadas durante a correção. Conte os
  campos de cada linha **antes** de montar a planilha, e confira o conjunto de
  ids contra o `lote-NN.md`.
- **Regex de data míope.** Já ignorou anos de três dígitos e `centuries` no
  plural. Todo padrão novo de data se testa contra a faixa inteira do catálogo,
  **de 500000 a.C. a hoje**. Este arquivo dizia "20000 a.C." até 01/01/2027 e
  estava errado: o menor `ano_inicio` real é **-500000**, na linha `Origens da
  guerra`. O piso foi descendo por adoção de canal — 3300 a.C. até o lote 77
  (Ancient Americas, povoamento das Américas) e depois mais fundo. A Idade da
  Pedra do lote 299 ficou presa nesse piso: o período real começa há ~3,3 milhões
  de anos, mas a linha foi cortada em 500000 a.C. para não flutuar sozinha na
  ponta da v3 (ver `paradas/parada-296-300.md`).
- **Frase evocativa não é data, e ponta de faixa não se estende por inferência**
  de gênero ou formato do episódio. Ache o evento real por trás da frase.
- **A fonte erra.** Quando o vídeo contradiz o fato conhecido, vale o fato, e a
  divergência vai para `notas`.

---

## Sem transcrições, sem contornos

Só a YouTube Data API oficial. Evidência = título, capítulos, descrição e tags.
Baixar legendas de terceiros exige OAuth do dono do vídeo; raspar o endpoint
interno viola os Termos de Serviço. Nunca usar cookies de conta logada nem proxy
para contornar bloqueio — troca um bloqueio de IP temporário por risco de
suspensão da conta.
