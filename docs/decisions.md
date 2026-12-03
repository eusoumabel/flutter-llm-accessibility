# Decisões

## ADR-R001 — O escopo do estudo é limitado a Semantics e Interaction

Status: Aceito

Contexto:
A especificação considera inicialmente outras categorias, mas o cronograma do projeto exige um benchmark inicial gerenciável.

Decisão:
O experimento principal focará em Semantics e Interaction, excluindo categorias mais amplas como contraste ou avaliação geral de UX.

Motivo:
Essas categorias são diretamente inferíveis a partir do código-fonte e são consistentes com o primeiro ciclo de pesquisa.

Data:
2026-09-30

## ADR-R002 — Tamanho e composição do dataset

Status: Aceito

Contexto:
O estudo é desenvolvido no âmbito de uma disciplina, sem número mínimo ou máximo de amostras imposto. A análise prevê resultados por categoria e por tipo de violação.

Decisão:
O dataset terá 6 amostras por subcategoria, totalizando 48 amostras e 80 variantes:

- 3 pares acessível/violação sintéticos;
- 1 par acessível/violação obtido por mutação de código real;
- 1 componente único de código real com violação pré-existente;
- 1 negativo difícil em formato de componente único.

Motivo:
A composição equilibra variantes positivas e negativas (40/40), cobre todas as subcategorias e mantém o custo experimental baixo (80 variantes × 2 prompts × 3 repetições × 2 modelos = 960 chamadas).

Consequências:
Com 5 variantes positivas por subcategoria, a análise por subcategoria é descritiva e sem poder estatístico. Essa limitação é registrada em ameaças à validade.

Data:
2026-10-18

## ADR-R003 — Limiar de tamanho de alvo interativo

Status: Aceito

Contexto:
As diretrizes de referência divergem: Material/Android 48 dp, iOS 44 pt, WCAG 2.5.5 (AAA) 44 px e WCAG 2.5.8 (AA) 24 px.

Decisão:
O limiar adotado é 48×48 dp. Variantes com violação de tamanho devem ter área interativa menor que 24×24 dp; variantes acessíveis devem ter área maior ou igual a 48×48 dp. Áreas entre 24 e 47 dp não compõem amostras.

Motivo:
48 dp é a diretriz verificada pelo próprio Flutter (`androidTapTargetGuideline`) e o mínimo padrão do Material. Restringir as violações a menos de 24 dp garante que elas violem todas as diretrizes de referência, tornando o ground truth incontestável.

Data:
2026-10-18

## ADR-R004 — Regras de desempate entre subcategorias

Status: Aceito

Contexto:
Algumas subcategorias se sobrepõem, especialmente SEM-03, SEM-05 e INT-03, o que tornaria o ground truth ambíguo.

Decisão:
A taxonomia é mantida, e as fronteiras são resolvidas por regras de desempate documentadas em [annotation_guidelines.md](annotation_guidelines.md).

Motivo:
Fundir subcategorias reduziria a granularidade da análise por tipo de violação.

Data:
2026-10-18

## ADR-R005 — Múltiplas violações por variante

Status: Aceito

Decisão:
Uma variante pode conter até 3 violações. Todas são listadas no ground truth, e o campo `subcategory` registra a violação principal. Amostras sintéticas e mutadas contêm uma única violação. Em código real, a violação principal é definida pela ordem de impacto documentada em [annotation_guidelines.md](annotation_guidelines.md).

Motivo:
Código real frequentemente contém mais de um problema; limitar a 3 e definir uma violação principal preserva a categorização da amostra. Manter as amostras sintéticas com uma única violação preserva o par mínimo.

Data:
2026-10-18

## ADR-R006 — Negativos difíceis

Status: Aceito

Decisão:
O dataset inclui negativos difíceis em formato de componente único, categorizados pela subcategoria que imitam, com `has_violation: false`.

Motivo:
Os negativos difíceis medem falsos positivos em casos plausíveis, além das variantes acessíveis dos pares.

Data:
2026-10-18

## ADR-R007 — Licenças aceitas para código externo

Status: Aceito

Contexto:
O repositório é distribuído sob licença MIT.

Decisão:
São aceitos apenas códigos sob MIT, BSD-2-Clause, BSD-3-Clause e Apache-2.0, preservando o aviso de copyright no `metadata.json`. Código sob GPL ou sem licença declarada é excluído.

Data:
2026-10-18

## ADR-R008 — Inventário de candidatos

Status: Aceito

Decisão:
Todo candidato de código real avaliado, incluído ou descartado, é registrado em `dataset/candidates.csv` com URL, commit, licença, decisão e motivo.

Motivo:
Garante rastreabilidade da triagem e permite reportar quantos candidatos foram avaliados e incluídos.

Data:
2026-10-18

## ADR-R009 — Versão de referência do Flutter

Status: Aceito

Contexto:
O comportamento semântico padrão dos widgets pode mudar entre versões do Flutter, o que afeta o ground truth.

Decisão:
A versão de referência é Flutter 3.41.8 (canal stable, Dart 3.11.5). O comportamento semântico padrão dos widgets é avaliado segundo essa versão.

Data:
2026-10-18

## ADR-R010 — Responsabilidade pelas amostras

Status: Aceito

Decisão:
Cada pesquisador é responsável por levantar e anotar uma parcela das amostras. Não há dupla anotação nem cálculo de concordância entre anotadores.

Consequências:
A ausência de dupla anotação é registrada como ameaça à validade interna.

Data:
2026-10-18

## ADR-R011 — Adaptação de código real

Status: Aceito

Contexto:
Componentes reais raramente são autocontidos: dependem de temas, strings de localização, gerenciadores de estado e pacotes do aplicativo de origem.

Decisão:
É permitida adaptação mínima documentada. O método `build` e todo o código relacionado à acessibilidade são preservados como no original. Apenas dependências externas (constantes de tema, strings de localização, gerenciadores de estado, pacotes de terceiros) são substituídas por literais, parâmetros ou equivalentes do Flutter padrão, e código não relacionado ao componente é removido. Cada alteração é registrada em `notes`.

Motivo:
Sem adaptação, poucos componentes reais poderiam ser incluídos e várias subcategorias ficariam sem cobertura.

Consequências:
As amostras de origem real deixam de ser cópias literais; a adaptação é registrada como ameaça à validade externa.

Data:
2026-10-18

## ADR-R012 — Contagem de violações por tipo

Status: Aceito

Decisão:
O limite de 3 violações por variante (ADR-R005) conta tipos distintos de violação, não ocorrências. Cada tipo recebe uma única entrada em `violations`, com `affected_lines` cobrindo todas as ocorrências daquele tipo.

Data:
2026-10-18

## ADR-R013 — Itens tocáveis sem papel de botão

Status: Aceito

Contexto:
`InkWell`, `InkResponse`, `GestureDetector` e `ListTile` com `onTap` expõem texto e ação de toque, mas não declaram papel de botão na versão de referência do Flutter (ADR-R009).

Decisão:
Itens de lista, cards e demais elementos tocáveis construídos com esses widgets, sem `button: true` (ou papel equivalente, como `link: true`), são classificados como SEM-03 (`missing_role`), inclusive quando apenas navegam ou abrem detalhes.

Consequências:
Muitos componentes reais passam a conter SEM-03, como violação principal ou secundária. Negativos difíceis não podem conter elementos tocáveis sem papel.

Data:
2026-10-18

## ADR-R014 — Preenchimento de lacunas de código real

Status: Aceito

Contexto:
Algumas células da composição planejada (ADR-R002) não têm candidato real adequado, por exemplo violações naturais de SEM-02 e INT-01 ou implementações acessíveis de INT-02.

Decisão:
Após uma busca adicional direcionada, as lacunas restantes são preenchidas assim:

- violação natural ausente: um par adicional por mutação de código real na mesma subcategoria;
- fonte acessível ausente para par por mutação: a variante acessível é construída pelos pesquisadores a partir de uma violação real, e a construção é documentada em `notes`;
- negativo difícil ausente: um componente real sem violação, ainda que semelhante à fonte de um par.

Data:
2026-10-18

## ADR-R015 — Tooltip externo não nomeia o controle

Status: Aceito

Contexto:
Na versão de referência do Flutter (ADR-R009), `Tooltip(message: ..., child: IconButton(...))` cria um nó semântico pai contendo apenas o tooltip e um nó filho com o papel de botão e a ação, sem nome. Já `IconButton(tooltip: ...)` atribui o tooltip ao próprio nó do botão. O `labeledTapTargetGuideline` do Flutter reprova o primeiro caso.

Decisão:
Um controle cujo nome acessível é fornecido apenas por um `Tooltip` externo, em nó distinto do nó que contém a ação, é classificado como SEM-01 (`missing_accessible_label`).

Consequências:
As amostras SEM_026 e SEM_027 foram reclassificadas como violações naturais de SEM-01; SEM_020 e INT_012 foram removidas do dataset, e as células correspondentes foram preenchidas com novos candidatos. Os IDs SEM_020 e INT_012 não são reutilizados.

Data:
2026-10-18

## ADR-R016 — Texto selecionável não é alvo interativo

Status: Aceito

Contexto:
`SelectableText` expõe a ação semântica de pressionar longamente para seleção de texto, e o Flutter verifica o tamanho desse alvo.

Decisão:
Texto selecionável não é considerado alvo interativo para INT-01 nem para a zona cinzenta da ADR-R003, pois a seleção de texto não é um controle.

Data:
2026-10-18

## ADR-R017 — Provedores e parâmetros dos modelos

Status: Aceito

Contexto:
O experimento passou a comparar Google Gemini e Anthropic Claude, substituindo a OpenAI. Os modelos atuais do Claude não aceitam `temperature` nem permitem desativar o raciocínio interno.

Decisão:
- Provedores: Gemini (`gemini-2.5-flash`) e Claude (`claude-opus-5-5`), executados na mesma rodada por meio de `LLM_PROVIDERS`.
- Gemini com `temperature` 0 e raciocínio no padrão do provedor.
- Claude sem `temperature` (amostragem padrão), com `effort` `low` e `max_tokens` 16000.
- Sem fallback automático para outro modelo em caso de recusa; recusas são registradas como resultado inválido.
- Modelos e parâmetros são definidos no `.env`, que prevalece sobre variáveis já exportadas no terminal, e registrados em `experiments/*/config.yaml` e em cada resposta bruta.

Motivo:
O Claude Opus 5.5 é o modelo atual recomendado; a ausência de temperatura é documentada e a variação resultante é medida pelas repetições. O fallback misturaria respostas de modelos diferentes na mesma condição experimental.

Consequências:
Os dois provedores não operam sob a mesma configuração de amostragem; a diferença é registrada como ameaça à validade.

Data:
2026-10-18

## ADR-R018 — Esquema de resposta comum

Status: Aceito

Contexto:
Os prompts pedem resposta em JSON sem definir um formato verificável, o que gera respostas malformadas e dificulta a normalização.

Decisão:
Os dois provedores recebem o mesmo JSON Schema (`prompts/response_schema.json`): um objeto com a lista `violations`, cujos itens têm `type` (texto livre), `affected_code`, `explanation` e `confidence` (`low`, `medium` ou `high`). O texto dos prompts não foi alterado.

Motivo:
O tipo em texto livre evita expor a taxonomia ao prompt P0 (zero-shot), preservando a comparação da RQ3. O valor categórico de confiança evita números fora do intervalo, pois o Claude não aplica restrições numéricas no esquema.

Consequências:
O casamento entre o tipo previsto e a subcategoria do ground truth exige um procedimento de mapeamento, ainda a ser definido. Até lá, as métricas consideram apenas a detecção de violação.

Data:
2026-10-18

## ADR-R019 — Versionamento das respostas brutas

Status: Aceito

Contexto:
As respostas brutas em `results/raw/` são a evidência original do experimento, mas estavam excluídas do Git pelo `.gitignore`.

Decisão:
`results/raw/` passa a ser versionado no Git, incluindo o registro de falhas `_errors.jsonl`. As respostas brutas não contêm chaves de API.

Motivo:
Garante rastreabilidade e reprodutibilidade da análise a partir da evidência original, que deve permanecer imutável.

Data:
2026-10-18

## ADR-R020 — Rodadas no lugar de piloto e experimento final

Status: Aceito

Contexto:
A divisão entre piloto e experimento final pressupunha uma configuração congelada após o piloto. A análise do piloto mostrou que a categorização, a taxonomia e os prompts continuarão sendo ajustados.

Decisão:
- O estudo passa a ser organizado em rodadas numeradas (`round_01`, `round_02`, …), cada uma com sua configuração em `experiments/round_NN/config.yaml`.
- O antigo piloto passa a ser a rodada 1 (`round_01`). Suas respostas brutas mantêm o identificador original `EXP_PILOT_001`; apenas os diretórios foram renomeados.
- O experimento final deixa de existir como condição separada.
- Cada configuração indica os arquivos de prompt e o esquema de resposta usados, e os prompts de cada versão ficam em `prompts/vN/`, para que rodadas anteriores continuem reproduzíveis.
- Cada rodada é executada uma vez (`repetitions: 1`).
- Os scripts recebem a rodada pelo argumento `--round`.

Motivo:
Rodadas registram a evolução do processo de categorização e dos prompts sem sobrescrever a evidência das rodadas anteriores.

Consequências:
A variação entre execuções de uma mesma configuração deixa de ser medida por repetições e passa a ser uma ameaça à validade. As comparações entre rodadas misturam mudanças de prompt, de esquema e de taxonomia, e cada rodada deve registrar o que mudou.

Data:
2026-11-10

## ADR-R021 — Grau de gravidade por subcategoria

Status: Aceito

Contexto:
A taxonomia não diferenciava a gravidade das violações. A ordem de impacto usada para escolher a violação principal (ADR-R005, [annotation_guidelines.md](annotation_guidelines.md)) já hierarquizava as subcategorias, mas não estava registrada na taxonomia nem era informada aos modelos.

Decisão:
A taxonomia (versão 1.1) passa a ter o campo `severity` em cada subcategoria, com a escala `severity_scale`, derivada da ordem de impacto:

| Gravidade | Definição | Subcategorias |
| --- | --- | --- |
| critical | Impede a operação do componente com tecnologia assistiva | SEM-05, INT-02, INT-03 |
| high | Impede a compreensão da finalidade do componente | SEM-01, SEM-02 |
| medium | O componente é utilizável, mas a informação sobre papel ou estado é incompleta | SEM-03, SEM-04 |
| low | O componente é utilizável, mas a interação exige esforço extra | INT-01 |

Motivo:
Reaproveita a hierarquia já usada na anotação, de modo que a violação principal do ground truth e a violação mais grave pedida ao modelo seguem o mesmo critério.

Consequências:
A gravidade é atribuída por subcategoria, não por caso. Os valores foram revisados e aceitos pelas pesquisadoras em 2026-11-22.

Data:
2026-11-10

## ADR-R022 — Prompts v2

Status: Aceito

Contexto:
Na rodada 1, o tipo em texto livre dificultou a comparação com a taxonomia, o P1 não listava as subcategorias e os modelos devolviam todas as violações encontradas.

Decisão:
- Os dois prompts e o esquema de resposta passam para a versão 2 (`prompts/v2/`). A versão 1 permanece em `prompts/v1/` para a rodada 1.
- O esquema ganha o campo obrigatório `severity` (`critical`, `high`, `medium` ou `low`) em cada violação.
- Os campos de texto da resposta são escritos em português do Brasil. O `affected_code` é copiado do código, e no P1 o `type` usa o nome do item da diretriz, sem tradução.
- O P1 lista as oito subcategorias da taxonomia com descrição e gravidade, e a escala de gravidade.
- Os dois prompts pedem apenas a violação mais grave. Em empate de gravidade, a que aparece primeiro no código, como na anotação (ADR-R005).
- O P0 continua sem a taxonomia; ele pede a gravidade sem definir a escala, para preservar a condição zero-shot. No P0, a violação mais grave é julgada pelo próprio modelo.

Motivo:
A resposta única permite comparar a predição de cada prompt com a violação principal do ground truth, nas mesmas condições para P0 e P1. No P1, o nome do item da diretriz facilita esse casamento.

Consequências:
- No P0 o modelo escolhe a violação mais grave sem conhecer a escala da taxonomia, então a escolha pode divergir da violação principal do ground truth mesmo quando o modelo encontra a violação anotada.
- O esquema é comum aos dois prompts e não limita o número de itens; o cumprimento da instrução de resposta única é verificado pelo campo `predicted_count` dos resultados normalizados.

Data:
2026-11-10

## ADR-R023 — Análise por comparação entre rodadas

Status: Aceito

Contexto:
Com o estudo organizado em rodadas (ADR-R020), a revisão cega dos falsos positivos da rodada 1 deixou de ser feita. A análise precisa mostrar o que muda nas respostas das LLMs quando o processo muda, sem perder as perguntas de pesquisa: a precisão na identificação de violações (RQ1) e o efeito do prompt com diretrizes em relação ao zero-shot (RQ2).

Decisão:
- Toda rodada é avaliada com a mesma bateria de medidas, calculada por `compare_rounds.py`, por modelo e prompt: conformidade (itens por resposta, respostas com no máximo um item), detecção binária (a mesma de `calculate_metrics.py`), violação principal entre as detecções (a subcategoria principal do ground truth entre os tipos previstos, em qualquer posição e na primeira), acerto de categoria, ruído (itens em código correto, fora do escopo, genéricos), gravidade (rodadas com prompts v2) e custo (tokens e latência).
- A RQ2 é reportada como a diferença P1 − P0 dentro de cada rodada.
- O tipo previsto é associado à taxonomia de forma semiautomática por `map_types.py`: chave da taxonomia ou nome do item da diretriz do P1 v2, depois palavras-chave em inglês e português. Os itens sem correspondência ou com mais de uma subcategoria são classificados pelas pesquisadoras em `analysis/type_mapping/type_mapping.csv` (`method=manual`), e essas linhas não são sobrescritas.
- Itens fora do escopo (contraste, cor, teclado, foco, movimento, escala de texto) não contam como erro de subcategoria; são contados à parte.
- A leitura qualitativa é feita numa planilha aberta, lado a lado, gerada por `build_round_comparison.py`, com modelos e prompts identificados e o resultado de cada variante em cada rodada.

Motivo:
Medidas fixas tornam as rodadas comparáveis, e a planilha aberta mostra onde cada mudança de processo ajudou ou piorou, variante por variante.

Consequências:
- Na rodada 1 os modelos devolvem várias violações e, a partir da rodada 2, apenas a mais grave. A violação principal é por isso reportada em qualquer posição e na primeira; só a primeira é comparável entre as duas rodadas.
- Enquanto houver itens sem mapeamento manual, as medidas de violação principal e categoria são provisórias.

Data:
2026-11-22

## ADR-R024 — Linha de base com ferramentas tradicionais

Status: Aceito

Contexto:
O objetivo O4 compara a abordagem com LLM às ferramentas tradicionais do ecossistema Flutter, que ainda não tinham sido executadas no dataset.

Decisão:
- Duas ferramentas são executadas nas 83 variantes, na versão de referência do Flutter (ADR-R009, 3.41.8, via `fvm spawn`), pelo projeto `baselines/flutter_static/` e pelo script `run_static_baseline.py`:
  - `flutter analyze` com o conjunto `flutter_lints`, a análise puramente estática;
  - as diretrizes de acessibilidade do `flutter_test` (`androidTapTargetGuideline`, `iOSTapTargetGuideline`, `labeledTapTargetGuideline`, `textContrastGuideline`), avaliadas num widget test por variante.
- Cada componente é construído pela expressão registrada em `baselines/flutter_static/harness.json`, gerada a partir dos parâmetros obrigatórios do construtor com valores padrão por tipo e corrigida à mão quando necessário. As duas variantes de um par usam a mesma expressão.
- A falha nas diretrizes de alvo de toque conta como INT-01, a falha em `labeledTapTargetGuideline` como SEM-01 e a falha de contraste como fora do escopo. A variante é considerada com violação quando alguma diretriz no escopo falha.

Motivo:
São as verificações de acessibilidade disponíveis no próprio SDK, sem dependências externas, e cobrem parte da taxonomia (INT-01 e SEM-01).

Consequências:
- Os widget tests renderizam o componente, então não são estritamente análise estática; são a referência automatizada mais próxima disponível no ecossistema.
- Os valores padrão do harness (por exemplo, `false` para estados booleanos) definem um único estado do componente, e violações que dependem de outro estado podem não aparecer.
- `flutter_lints` não tem regras de acessibilidade, então `flutter analyze` serve como registro de que a análise estática padrão não detecta essas violações.

Data:
2026-11-22

## ADR-R025 — Encerramento em duas rodadas e revisão assistida do mapeamento

Status: Aceito (o encerramento em duas rodadas foi alterado pela ADR-R026)

Contexto:
Com a apresentação final em 2026-12-07, restavam 99 tipos previstos sem subcategoria definida (vazios ou com mais de uma) e 13 variantes candidatas à revisão do ground truth (ADR-R023).

Decisão:
- O estudo seria encerrado com as rodadas 1 e 2; a ADR-R026 acrescentou a rodada 3.
- Os tipos pendentes recebem uma sugestão de subcategoria gerada pelo Claude, que aplica as regras de desempate da anotação ([annotation_guidelines.md](annotation_guidelines.md)) à afirmação do modelo (tipo e explicação), sem acesso ao ground truth da variante. Afirmações dentro de semântica ou interação, mas fora das oito subcategorias, recebem só a categoria; as que não são de semântica nem de interação (contraste, escala de texto, localização, feedback visual, comportamento funcional) ficam fora do escopo.
- Cada sugestão é confirmada ou alterada pelas pesquisadoras, item a item, e só então entra no mapeamento como `manual`.
- Uma amostra de 30 tipos mapeados automaticamente (semente 20261202) é classificada pelas pesquisadoras sem ver a resposta do script, e a concordância é reportada.
- As 13 variantes candidatas são revisadas pelas pesquisadoras, com a decisão e a justificativa registradas no research log.

Motivo:
A sugestão acelera a revisão sem tirar a decisão das pesquisadoras, e a amostra cega mede a qualidade do mapeamento automático que não foi revisado item a item.

Consequências:
- A sugestão pode ancorar a decisão das pesquisadoras; a proporção de sugestões alteradas é reportada.

Data:
2026-12-02

## ADR-R026 — Rodada 3: prompts v3

Status: Proposto

Contexto:
A análise das rodadas 1 e 2 mostrou três fontes de falso positivo que o prompt pode atacar: a confiança informada pelo Gemini não separa acertos de erros (quase sempre `high`, inclusive em código correto); o pedido de resposta em português levou o Gemini a apontar textos em inglês do componente como problema de localização; e parte das afirmações em código correto interpreta errado o comportamento padrão dos widgets (por exemplo, `excludeSemantics`). Além disso, a resposta única da rodada 2 era só uma instrução, verificada depois por `predicted_count`. Uma primeira execução da rodada 3, que voltava a pedir todas as violações, foi interrompida e descartada antes da análise.

Decisão:
Os prompts e o esquema v3 partem dos v2 e mudam quatro elementos:
- esquema: `violation` passa a ser um único objeto, ou `null` quando não há violação, em vez de uma lista; a resposta única passa a ser garantida pelo esquema;
- P0 e P1: definição explícita dos níveis de confiança (alta: visível no código; média: decorre do comportamento padrão documentado de um widget; baixa: depende de informação fora do código);
- P0 e P1: o idioma dos textos do componente não é problema de acessibilidade e não deve ser reportado;
- P1: um bloco com o comportamento semântico padrão dos widgets do Flutter 3.41 (controles Material, `IconButton` com `tooltip`, `Tooltip` externo, `GestureDetector`/`InkWell`/`ListTile`, `excludeSemantics`, `ExcludeSemantics`, `MergeSemantics`, `Image` e alvo de 48 dp).
Modelos e parâmetros não mudam (ADR-R017); uma execução (ADR-R020).

Hipóteses, verificadas contra a rodada 2 com a bateria da ADR-R023:
- H1: desaparecem os itens de localização em código correto, sobretudo no Gemini P0.
- H2: a confiança passa a separar acertos de erros também no Gemini (precisão nos itens `high` maior que a precisão geral).
- H3: o código correto acusado pelo Gemini P1 diminui, por efeito do bloco de comportamento padrão.
- H4: todas as respostas têm no máximo uma violação.

Consequências:
- Assim como na rodada 2, a rodada 3 muda mais de um elemento; a definição de confiança e o isolamento do idioma valem para os dois prompts, e o bloco do Flutter só para o P1, de modo que a diferença P1 − P0 da rodada 3 reflete também esse bloco.
- O bloco do Flutter descreve o comportamento padrão dos widgets, não as regras de desempate da anotação; o P0 continua sem a taxonomia.
- Os scripts leem os dois formatos de resposta (lista e objeto) por `response_violations` em `normalize_results.py`.

Data:
2026-12-02
