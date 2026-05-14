# Goal.md — AstroBio Target Intelligence

**Projeto:** AstroBio Target Intelligence  
**Tipo:** Pesquisa científica computacional + pacote Python + data product reprodutível  
**Foco do MVP:** priorização astrobiológica e observacional de exoplanetas potencialmente temperados ao redor de estrelas M/K  
**Horizonte do MVP:** 8 a 12 semanas  
**Data de referência:** 2026-05-12  
**Idioma do projeto:** código e documentação técnica em inglês; notas estratégicas podem estar em português  
**Resultado esperado:** pacote Python, dataset versionado, ranking explicável, dashboard simples e rascunho de preprint

---

## 1. North Star

Construir uma plataforma aberta e reprodutível em Python para responder:

> Quais exoplanetas potencialmente temperados ao redor de estrelas M/K são os alvos mais promissores para investigação astrobiológica e caracterização atmosférica, considerando dados públicos, incertezas, observabilidade e limitações científicas?

O projeto **não deve afirmar que um planeta é habitável ou que contém vida**. O objetivo científico defensável é criar um framework de **priorização**, **curadoria de evidência**, **propagação de incerteza** e **explicabilidade**.

---

## 2. Resultado final claro do MVP

Ao final do MVP, o repositório deve entregar:

1. **Pacote Python instalável**
   - Nome sugerido: `astrobio_targets`
   - Instalação local via `pip install -e .`
   - CLI funcional via `astrobio-targets ...`

2. **Data lake mínimo e reprodutível**
   - Dados brutos baixados de fontes públicas confiáveis.
   - Dados normalizados com unidades padronizadas.
   - Dados processados em Parquet/CSV.
   - Manifesto de proveniência com:
     - fonte;
     - endpoint;
     - data/hora de download;
     - query usada;
     - checksum;
     - versão do schema;
     - licença/citação quando disponível.

3. **Dataset final do MVP**
   - Arquivo principal: `data/processed/targets_v0.1.parquet`
   - Arquivo legível: `data/processed/targets_v0.1.csv`
   - Conteúdo: exoplanetas confirmados potencialmente temperados em torno de estrelas M/K, enriquecidos com parâmetros estelares, planetários, observacionais, métricas físicas, métricas de incerteza, flags de qualidade e score final.

4. **Ranking explicável**
   - Arquivo: `reports/ranked_targets_v0.1.csv`
   - Deve conter:
     - `rank`;
     - `pl_name`;
     - `hostname`;
     - classe espectral/temperatura estelar;
     - raio/massa/insolação/temperatura de equilíbrio;
     - flags de zona habitável;
     - TSM/ESM quando possível;
     - score físico;
     - score observacional;
     - score de robustez;
     - score final;
     - intervalo de confiança do score via Monte Carlo;
     - razões principais do ranking.

5. **Modelos baseline**
   - Pelo menos:
     - baseline heurístico físico;
     - regressão logística ou modelo linear regularizado;
     - Random Forest;
     - Gradient Boosting ou XGBoost/LightGBM, se disponível.
   - O ML deve ser usado como ferramenta de comparação e análise, não como “oráculo de habitabilidade”.

6. **Explicabilidade e análise de sensibilidade**
   - SHAP ou permutation importance.
   - Análise de estabilidade do ranking sob incertezas.
   - Identificação de features dominantes e potenciais vieses.

7. **Dashboard simples**
   - Streamlit ou Dash.
   - Deve permitir:
     - visualizar ranking;
     - filtrar por estrela M/K, distância, raio, massa, insolação, método de descoberta;
     - abrir ficha de um planeta;
     - visualizar intervalo de incerteza;
     - comparar score físico vs score observacional;
     - exportar tabela filtrada.

8. **Documentação científica**
   - `README.md`
   - `docs/data_sources.md`
   - `docs/methodology.md`
   - `docs/limitations.md`
   - `docs/reproducibility.md`

9. **Rascunho de preprint**
   - Arquivo: `paper/preprint_draft.md`
   - Estrutura mínima:
     - Abstract;
     - Introduction;
     - Data Sources;
     - Methods;
     - Candidate Selection;
     - Metrics;
     - Machine Learning Baselines;
     - Results;
     - Limitations;
     - Reproducibility Statement;
     - Conclusion.

10. **Comando único de reprodução**
    - `make reproduce`
    - Deve reconstruir ingestão, validação, features, ranking, modelos e relatórios a partir do zero, respeitando cache e manifestos.

---

## 3. Hipótese científica do MVP

Hipótese operacional:

> Uma combinação transparente de métricas físicas, observacionais e incerteza de medição gera uma priorização mais robusta e interpretável de exoplanetas temperados M/K do que rankings baseados em uma única métrica, como Earth Similarity Index, zona habitável binária ou TSM isolado.

Essa hipótese é testável por:

- comparação com o Habitable Worlds Catalog;
- sobreposição top-k com alvos conhecidos de alto interesse;
- estabilidade do ranking sob perturbação Monte Carlo;
- ablation study das famílias de features;
- explicabilidade local e global.

---

## 4. Escopo científico do MVP

### Incluído

- Exoplanetas confirmados.
- Foco em estrelas M/K ou faixa de temperatura estelar compatível.
- Foco em candidatos potencialmente temperados.
- Dados tabulares públicos e programáticos.
- Métricas físicas derivadas.
- Métricas de observabilidade.
- Propagação de incerteza.
- ML clássico explicável.
- Dashboard e documentação.
- Rascunho de paper.

### Opcional no MVP

- Incluir TOIs/candidatos TESS como módulo separado.
- Integrar curvas de luz TESS via MAST/exo.MAST.
- Integrar dados atmosféricos observados da tabela `spectra` do NASA Exoplanet Archive.
- Criar módulo RAG para literatura científica.

### Fora do MVP

- Alegar detecção de vida.
- Inferir composição atmosférica sem dados espectroscópicos adequados.
- Treinar deep learning em curvas de luz brutas.
- Simulação climática 3D.
- Reanálise completa de espectros JWST.
- Reproduzir catálogos inteiros sem necessidade.
- Usar labels de “habitabilidade” como verdade científica absoluta.

---

## 5. Fontes de dados prioritárias

### 5.1 NASA Exoplanet Archive

Uso principal:

- planetas confirmados;
- sistemas planetários;
- parâmetros estelares e planetários;
- candidatos TESS;
- dados de espectroscopia atmosférica, se aplicável.

Tabelas TAP prioritárias:

- `pscomppars`: Planetary Systems Composite Parameters.
- `ps`: Planetary Systems.
- `stellarhosts`: Stellar Hosts.
- `toi`: TESS Project Candidates, apenas se o módulo de candidatos for ativado.
- `spectra`: Atmospheric Spectroscopy, opcional.

Notas científicas:

- `pscomppars` é útil para estatística porque tende a ter uma linha por planeta e campos mais preenchidos.
- `pscomppars` pode combinar valores de referências diferentes; portanto, todo resultado científico deve registrar proveniência e flags de cautela.
- Para análise de um planeta específico, preferir `ps` quando a consistência por referência for importante.

Links úteis:

- https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html
- https://exoplanetarchive.ipac.caltech.edu/docs/pscp_about.html
- https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html

### 5.2 Gaia Archive / Gaia DR3

Uso principal:

- distância;
- astrometria;
- fotometria;
- crossmatch de estrelas hospedeiras;
- validação de parâmetros estelares quando possível.

Acesso recomendado:

- `astroquery.gaia`
- `pyvo`
- TAP/ADQL.

Links úteis:

- https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access
- https://gea.esac.esa.int/archive/
- https://astroquery.readthedocs.io/en/latest/gaia/gaia.html

### 5.3 MAST / TESS / Kepler / K2 / exo.MAST

Uso principal:

- curvas de luz e target pixel files, se o módulo observacional for expandido;
- TESS data products;
- exo.MAST para metadados e dados de exoplanetas observados;
- validação de disponibilidade observacional.

Links úteis:

- https://archive.stsci.edu/missions-and-data/tess
- https://archive.stsci.edu/tess/bulk_downloads.html
- https://exo.mast.stsci.edu/docs/getting_started.html
- https://astroquery.readthedocs.io/en/stable/mast/mast.html

### 5.4 TESS Input Catalog — TIC

Uso principal:

- parâmetros estelares;
- magnitudes;
- identificadores TIC;
- suporte ao cálculo de métricas observacionais.

Acesso recomendado:

- MAST;
- `astroquery.mast`;
- TAP TIC do STScI quando necessário.

Links úteis:

- https://tess.mit.edu/science/tess-input-catalogue/
- https://mast.stsci.edu/vo-tap/api/v0.1/tic/
- https://archive.stsci.edu/tess/tic_ctl.html

### 5.5 Habitable Worlds Catalog — HWC

Uso principal:

- benchmark externo;
- comparação com amostra conservadora/otimista;
- análise de sobreposição top-k;
- não usar como ground truth absoluto.

Links úteis:

- https://phl.upr.edu/hwc
- https://phl.upr.edu/hwc/data
- https://phl.upr.edu/projects/habitable-exoplanets-catalog

### 5.6 ExoFOP

Uso principal opcional:

- dados de follow-up;
- notas de observação;
- propriedades derivadas;
- priorização observacional e validação.

Links úteis:

- https://www.ipac.caltech.edu/project/exofop

---

## 6. Princípios de implementação para Codex

1. **Tudo deve ser reprodutível.**
   - Nunca depender de download manual sem registrar no manifesto.
   - Toda query deve ser salva em `queries/`.

2. **Unidades são obrigatórias.**
   - Usar `astropy.units` internamente para cálculos físicos.
   - Salvar unidades no schema e nos metadados.

3. **Incerteza é parte do dado, não detalhe opcional.**
   - Para todo parâmetro com `err1`/`err2`, preservar a incerteza assimétrica.
   - Quando a incerteza estiver ausente, registrar flag.

4. **Proveniência explícita.**
   - Toda coluna derivada deve ter documentação de fórmula, inputs, unidades e referência.
   - Toda coluna importada deve indicar origem.

5. **Não misturar ciência e engenharia de forma opaca.**
   - Separar ingestão, validação, features, ranking, ML e relatórios.

6. **Nada de claims fortes sem evidência.**
   - Evitar termos como “habitable planet” em resultados finais.
   - Usar “potentially temperate”, “candidate for follow-up”, “astrobiological interest score”.

7. **Testes científicos são tão importantes quanto testes de software.**
   - Testar fórmulas com casos de referência, especialmente Terra/Sol.

8. **ML deve ser interpretável.**
   - Sempre comparar com baseline físico simples.
   - Sempre reportar limitações e leakage risks.

---

## 7. Estrutura de repositório sugerida

```text
astrobio-target-intelligence/
├── Goal.md
├── README.md
├── pyproject.toml
├── Makefile
├── .gitignore
├── .pre-commit-config.yaml
├── configs/
│   ├── sources.yaml
│   ├── schema.yaml
│   ├── filters.yaml
│   ├── metrics.yaml
│   ├── ranking.yaml
│   └── model.yaml
├── queries/
│   ├── nea_pscomppars.sql
│   ├── nea_ps.sql
│   ├── nea_stellarhosts.sql
│   ├── nea_spectra.sql
│   ├── mast_tic_example.sql
│   └── gaia_crossmatch_example.sql
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── manifests/
├── notebooks/
│   ├── 00_source_smoke_tests.ipynb
│   ├── 01_candidate_funnel.ipynb
│   ├── 02_metrics_sanity_checks.ipynb
│   ├── 03_uncertainty_analysis.ipynb
│   ├── 04_model_baselines.ipynb
│   └── 05_figures_for_paper.ipynb
├── src/
│   └── astrobio_targets/
│       ├── __init__.py
│       ├── cli.py
│       ├── constants.py
│       ├── schemas.py
│       ├── provenance.py
│       ├── data/
│       │   ├── __init__.py
│       │   ├── nea.py
│       │   ├── gaia.py
│       │   ├── mast.py
│       │   ├── hwc.py
│       │   ├── exofop.py
│       │   └── cache.py
│       ├── validation/
│       │   ├── __init__.py
│       │   ├── units.py
│       │   ├── ranges.py
│       │   └── quality_flags.py
│       ├── features/
│       │   ├── __init__.py
│       │   ├── stellar.py
│       │   ├── planetary.py
│       │   ├── habitability.py
│       │   ├── observability.py
│       │   └── uncertainty.py
│       ├── ranking/
│       │   ├── __init__.py
│       │   ├── scoring.py
│       │   ├── weights.py
│       │   └── stability.py
│       ├── ml/
│       │   ├── __init__.py
│       │   ├── datasets.py
│       │   ├── baselines.py
│       │   ├── train.py
│       │   ├── evaluate.py
│       │   └── explain.py
│       ├── reports/
│       │   ├── __init__.py
│       │   ├── tables.py
│       │   ├── figures.py
│       │   └── manuscript.py
│       └── app/
│           ├── __init__.py
│           └── streamlit_app.py
├── tests/
│   ├── test_sources.py
│   ├── test_schemas.py
│   ├── test_units.py
│   ├── test_physics_metrics.py
│   ├── test_uncertainty.py
│   ├── test_ranking.py
│   └── test_reproducibility.py
├── docs/
│   ├── data_sources.md
│   ├── methodology.md
│   ├── metrics.md
│   ├── limitations.md
│   ├── reproducibility.md
│   └── api.md
├── reports/
│   ├── ranked_targets_v0.1.csv
│   ├── summary_v0.1.md
│   └── figures/
└── paper/
    ├── preprint_draft.md
    ├── references.bib
    └── figures/
```

---

## 8. Comandos esperados

```bash
make setup
make test
make ingest
make validate
make features
make rank
make train
make explain
make report
make app
make reproduce
```

CLI equivalente:

```bash
astrobio-targets ingest --sources nea,hwc
astrobio-targets validate
astrobio-targets features
astrobio-targets rank
astrobio-targets train --model random_forest
astrobio-targets explain
astrobio-targets report
```

---

## 9. Data model mínimo

### 9.1 Identificação

Campos mínimos:

```text
pl_name
hostname
source_catalog
source_table
source_reference
gaia_source_id
tic_id
ra
dec
sy_dist_pc
```

### 9.2 Parâmetros planetários

```text
pl_orbper_day
pl_orbsmax_au
pl_rade_rearth
pl_bmasse_mearth
pl_dens_g_cm3
pl_eqt_k
pl_insol_searth
pl_orbeccen
discoverymethod
disc_year
```

Para cada campo numérico importado, preservar quando existir:

```text
<field>_err_plus
<field>_err_minus
<field>_ref
<field>_quality_flag
```

### 9.3 Parâmetros estelares

```text
st_spectype
st_teff_k
st_rad_rsun
st_mass_msun
st_lum_lsun
st_met_dex
st_logg
st_age_gyr
sy_vmag
sy_jmag
sy_kmag
```

### 9.4 Features derivadas

```text
stellar_class_mk_flag
temperate_screen_flag
hz_inner_flux
hz_outer_flux
hz_conservative_flag
hz_optimistic_flag
incident_flux_derived
equilibrium_temperature_derived
density_derived
surface_gravity_m_s2
surface_gravity_earth
escape_velocity_km_s
escape_velocity_earth
scale_height_proxy
tsm
esm
observability_score
physical_interest_score
data_quality_score
uncertainty_score_width
final_priority_score
final_priority_score_p05
final_priority_score_p50
final_priority_score_p95
rank
```

### 9.5 Flags obrigatórias

```text
missing_mass_flag
missing_radius_flag
calculated_mass_flag
calculated_radius_flag
missing_stellar_radius_flag
missing_jmag_flag
high_eccentricity_flag
multi_reference_composite_flag
low_provenance_confidence_flag
hwc_conservative_match
hwc_optimistic_match
```

---

## 10. Métricas físicas mínimas

### 10.1 Insolação

Em unidades relativas à Terra:

```text
S / S_earth = (L_star / L_sun) / (a / AU)^2
```

Se `a` estiver ausente, estimar com a terceira lei de Kepler usando massa estelar e período orbital. Marcar como derivado.

### 10.2 Temperatura de equilíbrio

Implementar com parâmetros configuráveis:

```text
T_eq = T_star * sqrt(R_star / (2a)) * (1 - A_B)^(1/4)
```

Configuração padrão inicial:

```yaml
bond_albedo_default: 0.3
redistribution_assumption: full
```

Todo resultado deve indicar que temperatura de equilíbrio não é temperatura de superfície.

### 10.3 Densidade

Em unidades terrestres:

```text
rho_rel = M_p / R_p^3
rho = rho_rel * rho_earth
```

### 10.4 Gravidade superficial

Em unidades terrestres:

```text
g_rel = M_p / R_p^2
g = g_rel * g_earth
```

### 10.5 Velocidade de escape

Em unidades terrestres:

```text
v_esc_rel = sqrt(M_p / R_p)
v_esc = v_esc_rel * v_esc_earth
```

### 10.6 Zona habitável

Implementação em duas fases:

1. **MVP screening simples**
   - Usar limites configuráveis em `configs/filters.yaml`.
   - Exemplo inicial:
     - `optimistic_flux_min`
     - `optimistic_flux_max`
     - `conservative_flux_min`
     - `conservative_flux_max`
   - Esses limites devem ser claramente tratados como filtro operacional, não verdade climática.

2. **Versão científica**
   - Implementar modelo de zona habitável baseado em literatura revisada por pares.
   - Guardar coeficientes em `configs/metrics.yaml`.
   - Testar com casos Sol/Terra.
   - Documentar referência no `paper/references.bib`.

### 10.7 Transmission Spectroscopy Metric — TSM

Implementar seguindo literatura e com checagens de sanidade:

```text
TSM ∝ scale_factor * (R_p^3 * T_eq) / (M_p * R_star^2) * 10^(-Jmag/5)
```

Critérios de sanidade:

- TSM aumenta quando a estrela é mais brilhante em J.
- TSM aumenta quando o planeta tem raio maior, mantendo massa comparável.
- TSM diminui quando massa planetária aumenta.
- TSM aumenta quando raio estelar diminui.
- TSM deve ser `null` quando faltam massa, raio, raio estelar ou magnitude J, salvo se houver imputação explicitamente marcada.

### 10.8 Emission Spectroscopy Metric — ESM

Implementar como métrica opcional no MVP.

Critérios:

- Não forçar ESM quando os dados necessários estiverem ausentes.
- Documentar fórmula e referência.
- Usar principalmente como métrica observacional complementar.

### 10.9 Data Quality Score

Combinar:

- fração de campos essenciais presentes;
- número de campos derivados vs medidos;
- presença de incertezas;
- qualidade de proveniência;
- consistência entre fontes;
- flags de cautela.

Não esconder dados ruins: mostrar flags.

---

## 11. Ranking

O ranking final deve ser modular e auditável.

### 11.1 Scores componentes

```text
physical_interest_score
observability_score
data_quality_score
uncertainty_penalty
final_priority_score
```

### 11.2 Fórmula inicial

Usar fórmula configurável, por exemplo:

```text
final_priority_score =
    w_physical * physical_interest_score
  + w_observability * observability_score
  + w_quality * data_quality_score
  - w_uncertainty * uncertainty_penalty
```

Pesos em `configs/ranking.yaml`.

### 11.3 Regras

- Nunca ordenar apenas por ESI, TSM ou HWC.
- Mostrar decomposição do score.
- Mostrar intervalo de confiança.
- Permitir ranking alternativo por:
  - interesse físico;
  - observabilidade;
  - robustez de dados;
  - equilíbrio físico + observacional.

### 11.4 Explicação local do ranking

Para cada planeta no top 20, gerar:

```text
why_ranked_high
why_ranked_low_or_uncertain
dominant_positive_features
dominant_negative_features
data_caveats
```

---

## 12. ML clássico

### 12.1 Objetivo do ML

O ML deve responder:

> Os padrões tabulares de alvos reconhecidos como interessantes por catálogos externos e literatura podem ser aproximados por features físicas/observacionais explicáveis?

O ML não deve responder:

> Este planeta tem vida?

### 12.2 Labels possíveis

Usar labels fracos e transparentes:

1. `hwc_conservative_match`
2. `hwc_optimistic_match`
3. `known_high_interest_target`, apenas se curado manualmente e documentado.
4. `observability_high`, definido por thresholds transparentes de TSM/ESM/brilho.

### 12.3 Modelos baseline

Implementar pelo menos:

```text
LogisticRegression
RandomForestClassifier ou RandomForestRegressor
GradientBoostingClassifier/Regressor
XGBoost ou LightGBM, se dependência for aceita
```

### 12.4 Split e leakage

- Split por sistema estelar, não apenas por planeta, quando possível.
- Evitar incluir diretamente `hwc_*` como feature se for label.
- Se usar ESI ou HWC-derived metrics, executar ablation sem essas métricas.
- Reportar risco de circularidade.

### 12.5 Métricas de avaliação

Para classificação:

```text
ROC AUC
PR AUC
F1
balanced accuracy
calibration curve
```

Para ranking:

```text
precision@k
recall@k
NDCG@k
Kendall tau
Spearman correlation
top-k overlap com HWC
```

### 12.6 Explicabilidade

Obrigatório:

- permutation importance ou SHAP;
- análise de ablação;
- comparação com baseline físico;
- seção de limitações.

---

## 13. Incerteza

### 13.1 Monte Carlo

Para cada planeta:

1. Amostrar parâmetros de entrada usando incertezas assimétricas quando existirem.
2. Recalcular features derivadas.
3. Recalcular scores.
4. Salvar percentis:
   - p05;
   - p16;
   - p50;
   - p84;
   - p95.

### 13.2 Tratamento de incertezas ausentes

Estratégia por ordem:

1. Se a fonte fornece erro, usar.
2. Se há múltiplas referências, estimar dispersão e marcar.
3. Se não há erro, usar `null` e reduzir `data_quality_score`.
4. Evitar inventar incertezas sem documentação.

### 13.3 Estabilidade de ranking

Calcular:

```text
rank_median
rank_p05
rank_p95
rank_std
top_k_stability
```

Um planeta com alto score mas baixa estabilidade deve aparecer como “promissor porém incerto”.

---

## 14. Checkpoints iterativos

## Checkpoint 0 — Bootstrapping reprodutível

**Objetivo:** criar base de engenharia sólida.

### Tarefas

- Criar estrutura do repositório.
- Criar `pyproject.toml`.
- Configurar:
  - Python >= 3.11;
  - `ruff`;
  - `pytest`;
  - `mypy` ou `pyright`;
  - `pre-commit`;
  - `pandas` ou `polars`;
  - `numpy`;
  - `astropy`;
  - `astroquery`;
  - `pyvo`;
  - `pydantic`;
  - `scikit-learn`;
  - `streamlit`;
  - `matplotlib`;
  - `pyyaml`.
- Criar CLI mínima.
- Criar Makefile.
- Criar teste smoke.

### Entregáveis

```text
pyproject.toml
Makefile
src/astrobio_targets/
tests/test_smoke.py
README.md inicial
```

### Critérios de aceitação

- `make setup` funciona.
- `make test` passa.
- `astrobio-targets --help` funciona.
- `ruff check .` passa.
- README explica o objetivo sem claims excessivos.

### Prompt sugerido para Codex

```text
Create the initial Python project structure for an installable package named astrobio_targets. Add pyproject.toml, CLI entrypoint, Makefile, ruff/pytest configuration, and a smoke test. Keep the code modular and ready for scientific data pipelines.
```

---

## Checkpoint 1 — Ingestão do NASA Exoplanet Archive

**Objetivo:** baixar e cachear dados primários de exoplanetas.

### Tarefas

- Implementar adapter `data/nea.py`.
- Consultar TAP do NASA Exoplanet Archive.
- Baixar `pscomppars`.
- Baixar subconjunto de `ps`, se necessário.
- Salvar queries em `queries/`.
- Salvar dados brutos em `data/raw/nea/`.
- Criar manifesto em `data/manifests/nea_pscomppars_manifest.json`.
- Implementar cache para evitar downloads repetidos.
- Criar testes com mock de resposta TAP.

### Entregáveis

```text
src/astrobio_targets/data/nea.py
queries/nea_pscomppars.sql
data/raw/nea/pscomppars_<date>.parquet
data/manifests/nea_pscomppars_manifest.json
tests/test_sources.py
```

### Critérios de aceitação

- `make ingest SOURCES=nea` baixa ou carrega cache.
- Manifesto contém query, endpoint, data e checksum.
- Pipeline não quebra se a rede falhar após cache existente.
- Pelo menos 20 colunas essenciais são baixadas.
- Teste com mock garante que parser e cache funcionam.

### Prompt sugerido para Codex

```text
Implement a NASA Exoplanet Archive TAP adapter using pyvo. It should run a saved ADQL query against pscomppars, save raw results to Parquet, write a provenance manifest with endpoint/query/timestamp/checksum, and support cached execution.
```

---

## Checkpoint 2 — Ingestão HWC e benchmark externo

**Objetivo:** integrar o Habitable Worlds Catalog como benchmark, não como verdade absoluta.

### Tarefas

- Implementar adapter `data/hwc.py`.
- Baixar ou carregar tabela HWC.
- Normalizar nomes de planetas.
- Criar match com `pl_name`.
- Criar flags:
  - `hwc_conservative_match`;
  - `hwc_optimistic_match`.
- Documentar limitações do HWC.
- Criar relatório de sobreposição.

### Entregáveis

```text
src/astrobio_targets/data/hwc.py
data/raw/hwc/
data/interim/hwc_normalized.parquet
reports/hwc_overlap.md
tests/test_hwc.py
```

### Critérios de aceitação

- HWC é carregado de forma reproduzível.
- Matches são insensíveis a pequenos problemas de capitalização/espaçamento.
- Relatório mostra:
  - total de planetas no HWC;
  - quantos foram encontrados no NEA;
  - quais não deram match;
  - motivo provável.
- HWC não é usado como feature quando for label.

### Prompt sugerido para Codex

```text
Implement an HWC adapter that loads the Habitable Worlds Catalog data, normalizes planet names, joins it to the NEA planet table, and creates conservative/optimistic benchmark flags. Add a report listing matched and unmatched planets.
```

---

## Checkpoint 3 — Enriquecimento Gaia/TIC/MAST

**Objetivo:** enriquecer estrelas hospedeiras com identificadores e parâmetros observacionais.

### Tarefas

- Implementar adapters:
  - `data/gaia.py`;
  - `data/mast.py`.
- Criar estratégia de crossmatch:
  - por identificadores quando disponíveis;
  - por coordenadas quando necessário;
  - por host name como fallback.
- Integrar TIC quando possível.
- Preservar magnitudes importantes:
  - J;
  - K;
  - V;
  - G.
- Preservar distância e astrometria.
- Criar flags de match:
  - `gaia_match_method`;
  - `tic_match_method`;
  - `crossmatch_confidence`.

### Entregáveis

```text
src/astrobio_targets/data/gaia.py
src/astrobio_targets/data/mast.py
queries/gaia_crossmatch_example.sql
queries/mast_tic_example.sql
data/interim/stellar_enriched.parquet
reports/crossmatch_quality.md
tests/test_crossmatch.py
```

### Critérios de aceitação

- Pelo menos 80% dos candidatos filtrados têm distância ou magnitude útil.
- Matches ambíguos são marcados, não silenciosamente aceitos.
- Crossmatch por coordenadas usa tolerância configurável.
- Relatório mostra taxa de match e exemplos de falha.

### Prompt sugerido para Codex

```text
Implement Gaia and MAST/TIC enrichment modules with a conservative crossmatch strategy. Prefer identifiers, fall back to coordinates, store match method/confidence, and generate a crossmatch quality report.
```

---

## Checkpoint 4 — Schemas, unidades e validação

**Objetivo:** transformar dados brutos em tabela científica confiável.

### Tarefas

- Criar `schemas.py` com modelos Pydantic.
- Criar validação de unidades.
- Criar ranges físicos plausíveis.
- Padronizar nomes de colunas.
- Converter:
  - raio planetário para Earth radii;
  - massa planetária para Earth masses;
  - semi-major axis para AU;
  - período para dias;
  - raio estelar para Solar radii;
  - massa estelar para Solar masses;
  - temperatura para Kelvin;
  - distância para parsec.
- Preservar erros assimétricos.
- Criar flags de qualidade.

### Entregáveis

```text
src/astrobio_targets/schemas.py
src/astrobio_targets/validation/units.py
src/astrobio_targets/validation/ranges.py
src/astrobio_targets/validation/quality_flags.py
data/interim/normalized_catalog.parquet
reports/data_quality.md
tests/test_units.py
tests/test_schemas.py
```

### Critérios de aceitação

- `make validate` gera catálogo normalizado.
- Campos com unidades incompatíveis falham teste.
- Campos ausentes essenciais são reportados.
- Nenhum planeta é removido sem log de motivo.
- Relatório lista missingness por feature.

### Prompt sugerido para Codex

```text
Create strict data schemas and validation utilities for the exoplanet catalog. Standardize units with astropy, preserve asymmetric uncertainties, add quality flags, and generate a data quality report.
```

---

## Checkpoint 5 — Funil de candidatos M/K temperados

**Objetivo:** definir o recorte científico inicial.

### Tarefas

- Implementar filtros em `configs/filters.yaml`.
- Selecionar estrelas M/K por:
  - `st_spectype`, quando disponível;
  - ou faixa de `st_teff_k`.
- Selecionar planetas com potencial temperado por:
  - insolação quando disponível;
  - temperatura de equilíbrio quando disponível;
  - semi-major axis + luminosidade quando necessário.
- Separar:
  - amostra conservadora;
  - amostra ampla;
  - amostra exploratória.
- Criar candidate funnel.

### Entregáveis

```text
configs/filters.yaml
src/astrobio_targets/features/stellar.py
src/astrobio_targets/features/habitability.py
data/processed/candidate_sample_v0.1.parquet
reports/candidate_funnel.md
reports/figures/candidate_funnel.png
tests/test_candidate_filters.py
```

### Critérios de aceitação

- Relatório mostra quantos planetas passam em cada etapa.
- Filtros são configuráveis, não hard-coded.
- Estrelas sem tipo espectral, mas com `st_teff`, são tratadas.
- Nenhum filtro científico é aplicado sem documentação.

### Prompt sugerido para Codex

```text
Implement a configurable candidate funnel for confirmed exoplanets around M/K stars with potentially temperate conditions. Use spectral type when available and stellar effective temperature as fallback. Generate a funnel report and figure.
```

---

## Checkpoint 6 — Engine de métricas físicas

**Objetivo:** calcular features científicas auditáveis.

### Tarefas

- Implementar:
  - insolação derivada;
  - temperatura de equilíbrio derivada;
  - densidade;
  - gravidade superficial;
  - velocidade de escape;
  - proxy de escala de altura;
  - HZ flags;
  - TSM;
  - ESM opcional.
- Criar testes com casos de referência:
  - Terra/Sol;
  - planeta sem massa;
  - planeta sem raio;
  - estrela sem magnitude J.
- Documentar fórmulas em `docs/metrics.md`.

### Entregáveis

```text
src/astrobio_targets/features/planetary.py
src/astrobio_targets/features/observability.py
src/astrobio_targets/features/habitability.py
docs/metrics.md
data/processed/features_v0.1.parquet
tests/test_physics_metrics.py
```

### Critérios de aceitação

- Terra/Sol produz valores próximos de:
  - insolação = 1;
  - temperatura de equilíbrio ~255 K para albedo 0.3;
  - gravidade = 1 g terrestre;
  - velocidade de escape = 1 vesc terrestre.
- TSM só é calculado quando inputs essenciais existem.
- Toda feature derivada tem coluna de flag/proveniência.
- Fórmulas são documentadas.

### Prompt sugerido para Codex

```text
Implement physical and observability metrics for exoplanet target prioritization. Include unit-safe calculations, Earth/Sun sanity tests, missing-data flags, and documentation of each formula.
```

---

## Checkpoint 7 — Propagação de incerteza

**Objetivo:** gerar intervalos robustos para métricas e scores.

### Tarefas

- Implementar Monte Carlo em `features/uncertainty.py`.
- Suportar incertezas assimétricas.
- Recalcular métricas por amostra.
- Gerar percentis por planeta.
- Criar análise de estabilidade de ranking.
- Permitir configuração:
  - número de amostras;
  - seed;
  - parâmetros incluídos.

### Entregáveis

```text
src/astrobio_targets/features/uncertainty.py
src/astrobio_targets/ranking/stability.py
data/processed/features_uncertainty_v0.1.parquet
reports/uncertainty_analysis.md
reports/figures/score_uncertainty_top20.png
tests/test_uncertainty.py
```

### Critérios de aceitação

- Execução é reprodutível com seed.
- Percentis são salvos.
- Planetas com incerteza ausente são marcados.
- Top 20 mostra score mediano e intervalo.
- Ranking instável é claramente identificado.

### Prompt sugerido para Codex

```text
Add Monte Carlo uncertainty propagation for exoplanet metrics and ranking scores. Preserve asymmetric errors, output percentiles, compute rank stability, and generate an uncertainty analysis report.
```

---

## Checkpoint 8 — Ranking heurístico explicável

**Objetivo:** criar ranking v0.1 antes de ML.

### Tarefas

- Implementar scores componentes.
- Normalizar features com métodos robustos.
- Criar pesos configuráveis.
- Gerar ranking final.
- Criar explicações locais.
- Criar relatório top 20.

### Entregáveis

```text
configs/ranking.yaml
src/astrobio_targets/ranking/scoring.py
src/astrobio_targets/ranking/weights.py
data/processed/ranked_targets_v0.1.parquet
reports/ranked_targets_v0.1.csv
reports/top20_target_cards.md
tests/test_ranking.py
```

### Critérios de aceitação

- `make rank` gera ranking.
- Scores componentes são visíveis.
- Pesos podem ser alterados sem mudar código.
- Top 20 tem explicação textual curta por planeta.
- Ranking não depende de uma única métrica.

### Prompt sugerido para Codex

```text
Implement an explainable heuristic ranking system with configurable component weights. Produce ranked_targets_v0.1, score decomposition, uncertainty intervals, and top-20 target cards.
```

---

## Checkpoint 9 — ML baselines

**Objetivo:** comparar ranking físico com modelos clássicos.

### Tarefas

- Criar dataset de ML.
- Definir labels fracos.
- Treinar:
  - Logistic Regression;
  - Random Forest;
  - Gradient Boosting.
- Avaliar classificação e ranking.
- Criar ablation:
  - sem observability;
  - sem physical;
  - sem quality;
  - sem HWC-derived;
  - apenas baseline físico.
- Salvar modelos e métricas.

### Entregáveis

```text
src/astrobio_targets/ml/datasets.py
src/astrobio_targets/ml/baselines.py
src/astrobio_targets/ml/train.py
src/astrobio_targets/ml/evaluate.py
models/
reports/ml_baselines.md
reports/figures/model_comparison.png
tests/test_ml_dataset.py
```

### Critérios de aceitação

- ML roda com `make train`.
- Métricas são salvas em JSON/CSV.
- Risco de circularidade é documentado.
- Baseline físico aparece na comparação.
- Nenhuma feature-label leakage óbvia.

### Prompt sugerido para Codex

```text
Build ML baseline training and evaluation for weak labels such as HWC conservative/optimistic membership. Prevent leakage, include ablation studies, compare against the heuristic ranking, and save metrics/reports.
```

---

## Checkpoint 10 — Explicabilidade, auditoria e robustez

**Objetivo:** entender por que o sistema prioriza certos alvos.

### Tarefas

- Implementar SHAP ou permutation importance.
- Criar explicação global.
- Criar explicações locais para top 20.
- Criar análise de sensibilidade dos pesos do ranking.
- Criar auditoria de missingness.
- Verificar comportamento em casos problemáticos.

### Entregáveis

```text
src/astrobio_targets/ml/explain.py
reports/explainability.md
reports/figures/feature_importance.png
reports/figures/ranking_sensitivity.png
reports/audit_notes.md
```

### Critérios de aceitação

- Relatório lista features dominantes.
- Top 20 tem explicação local.
- Análise mostra se ranking muda drasticamente com pesos.
- Missing data não é escondido.
- Limitações são explícitas.

### Prompt sugerido para Codex

```text
Add explainability and auditing: global feature importance, local explanations for top targets, ranking weight sensitivity, missing-data audit, and a concise limitations report.
```

---

## Checkpoint 11 — Dashboard e exploração

**Objetivo:** tornar o resultado navegável.

### Tarefas

- Criar app Streamlit.
- Visualizar ranking.
- Filtrar candidatos.
- Mostrar target cards.
- Mostrar gráficos:
  - raio vs insolação;
  - TSM vs distância;
  - score físico vs score observacional;
  - intervalo de score;
  - top-k estabilidade.
- Exportar tabela filtrada.

### Entregáveis

```text
src/astrobio_targets/app/streamlit_app.py
reports/dashboard_screenshot.png
docs/dashboard.md
```

### Critérios de aceitação

- `make app` abre dashboard.
- App roda sem baixar dados de novo.
- Filtros principais funcionam.
- Top target card mostra métricas, flags e caveats.
- Export CSV funciona.

### Prompt sugerido para Codex

```text
Create a Streamlit dashboard for exploring the ranked exoplanet targets. Include filters, target cards, metric plots, uncertainty intervals, and CSV export.
```

---

## Checkpoint 12 — Documentação, pacote e reprodução

**Objetivo:** preparar o projeto para GitHub/Zenodo.

### Tarefas

- Completar README.
- Criar documentação em `docs/`.
- Criar guia de reprodução.
- Criar licença.
- Criar CITATION.cff.
- Criar dataset card.
- Criar release notes v0.1.
- Garantir que `make reproduce` funciona em ambiente limpo.

### Entregáveis

```text
README.md
docs/
CITATION.cff
LICENSE
DATASET_CARD.md
RELEASE_NOTES.md
data/manifests/final_manifest_v0.1.json
```

### Critérios de aceitação

- Novo usuário consegue rodar o pipeline lendo o README.
- `make reproduce` funciona.
- Manifesto final inclui todos os arquivos relevantes.
- Documentação explica limitações científicas.
- Dataset final tem schema e descrição.

### Prompt sugerido para Codex

```text
Prepare the project for an open-source v0.1 release. Add complete documentation, CITATION.cff, dataset card, release notes, final provenance manifest, and ensure make reproduce runs end-to-end.
```

---

## Checkpoint 13 — Rascunho de preprint

**Objetivo:** transformar o MVP em narrativa científica publicável.

### Tarefas

- Criar `paper/preprint_draft.md`.
- Gerar figuras.
- Gerar tabelas.
- Escrever metodologia.
- Escrever limitações.
- Escrever reproducibility statement.
- Preparar bibliografia inicial.

### Entregáveis

```text
paper/preprint_draft.md
paper/references.bib
paper/figures/
reports/paper_tables/
```

### Estrutura sugerida

```text
Title:
An Uncertainty-Aware Framework for Prioritizing Potentially Temperate Exoplanets Around M/K Stars for Astrobiological Follow-up

Abstract
1. Introduction
2. Data Sources
3. Candidate Selection
4. Physical and Observational Metrics
5. Uncertainty Propagation
6. Ranking Framework
7. Machine Learning Baselines
8. Results
9. Discussion
10. Limitations
11. Reproducibility and Data Availability
12. Conclusion
```

### Figuras mínimas

1. Arquitetura do pipeline.
2. Funil de seleção de candidatos.
3. Distribuição raio/insolação dos candidatos.
4. Ranking top 20 com intervalos de incerteza.
5. Comparação com HWC.
6. Feature importance ou SHAP.
7. Sensibilidade do ranking aos pesos.

### Tabelas mínimas

1. Fontes de dados e campos usados.
2. Métricas físicas e fórmulas.
3. Top 20 candidatos.
4. Comparação dos modelos baseline.
5. Limitações e mitigação.

### Critérios de aceitação

- Paper draft é autocontido.
- Não faz claims de detecção de vida.
- Todas as fontes de dados são citadas.
- Método é reproduzível.
- Limitações são explícitas.
- Figuras e tabelas são geradas pelo pipeline.

### Prompt sugerido para Codex

```text
Generate a preprint draft in Markdown from the project reports, figures, and tables. The paper should emphasize uncertainty-aware target prioritization, reproducibility, limitations, and comparison against external benchmarks without claiming habitability or life detection.
```

---

## 15. Linha do tempo sugerida — 8 a 12 semanas

### Semana 1

- Checkpoint 0
- Checkpoint 1 parcial
- Smoke tests de fontes

### Semana 2

- Checkpoint 1 completo
- Checkpoint 2
- Primeira tabela NEA + HWC

### Semana 3

- Checkpoint 3
- Checkpoint 4
- Primeiro catálogo normalizado

### Semana 4

- Checkpoint 5
- Checkpoint 6 parcial
- Candidate funnel + primeiras métricas

### Semana 5

- Checkpoint 6 completo
- Testes científicos
- Primeira versão de `features_v0.1`

### Semana 6

- Checkpoint 7
- Checkpoint 8
- Primeiro ranking com incerteza

### Semana 7

- Checkpoint 9
- Baselines ML
- Avaliação e ablations

### Semana 8

- Checkpoint 10
- Explainability
- Auditoria e limitações

### Semanas 9–10

- Checkpoint 11
- Dashboard
- Refinamento de ranking
- Documentação técnica

### Semanas 11–12

- Checkpoint 12
- Checkpoint 13
- Release v0.1
- Draft de preprint

---

## 16. Critérios finais de sucesso

O MVP será considerado concluído quando:

1. `make reproduce` executa o pipeline completo.
2. O dataset `targets_v0.1` é gerado com schema documentado.
3. O ranking `ranked_targets_v0.1.csv` é gerado com decomposição de score.
4. O top 20 tem intervalos de incerteza.
5. O dashboard permite explorar o ranking.
6. O relatório de limitações existe e é honesto.
7. Os modelos baseline rodam e são comparados ao ranking heurístico.
8. A explicabilidade mostra quais features influenciam o ranking.
9. O projeto tem documentação suficiente para outra pessoa reproduzir.
10. O draft de preprint está pronto para revisão humana.

---

## 17. Testes científicos obrigatórios

### Terra/Sol

Criar fixture sintética:

```text
M_p = 1 M_earth
R_p = 1 R_earth
M_star = 1 M_sun
R_star = 1 R_sun
L_star = 1 L_sun
a = 1 AU
T_star = 5772 K
Bond albedo = 0.3
```

Esperado:

```text
incident_flux ≈ 1 S_earth
equilibrium_temperature ≈ 255 K
surface_gravity_earth ≈ 1
escape_velocity_earth ≈ 1
density ≈ rho_earth
```

### Missing mass

- TSM deve ser `null` ou usar massa imputada explicitamente marcada.
- `missing_mass_flag = true`.

### Missing stellar radius

- TSM deve ser `null`.
- `missing_stellar_radius_flag = true`.

### Dados compostos

- Se campo vem de `pscomppars`, marcar possibilidade de composição multi-referência.
- Relatório deve alertar.

### Uncertainty

- Com seed fixa, Monte Carlo deve reproduzir mesmos percentis.
- Se erro aumenta, intervalo do score deve aumentar.

---

## 18. Métricas de engenharia

Alvos mínimos:

```text
test coverage >= 70% no MVP
ruff sem erros
mypy/pyright sem erros graves nos módulos centrais
nenhum notebook necessário para reproduzir pipeline principal
todos os outputs versionados por data/schema
toda fonte externa com manifesto
```

Preferências:

- `polars` para performance em tabelas grandes, se necessário.
- `pandas` é aceitável para MVP.
- `duckdb` pode ser usado para consultas locais.
- `dvc` pode ser adicionado após MVP, se o volume de dados crescer.

---

## 19. Riscos e mitigação

### Risco: dados incompletos

Mitigação:

- flags de missingness;
- score de qualidade;
- evitar imputação silenciosa;
- análise de sensibilidade.

### Risco: `pscomppars` mistura referências

Mitigação:

- documentar;
- usar `ps` em análises de alvos específicos;
- adicionar flag de cautela;
- não superinterpretar pequenas diferenças.

### Risco: label circular com HWC

Mitigação:

- HWC é benchmark externo, não verdade absoluta;
- ablation sem features derivadas de HWC;
- reportar circularidade.

### Risco: ranking vira opinião arbitrária

Mitigação:

- pesos configuráveis;
- análise de sensibilidade;
- mostrar decomposição;
- comparar múltiplos rankings.

### Risco: overclaim científico

Mitigação:

- revisar linguagem;
- usar “potentially temperate” e “follow-up priority”;
- seção forte de limitações;
- evitar “vida”, “habitável confirmado” ou “bioassinatura detectada”.

### Risco: APIs mudam

Mitigação:

- adapters isolados;
- testes com mocks;
- manifestos;
- queries salvas;
- fallback para cache.

---

## 20. Roadmap pós-MVP

### v0.2 — Curvas de luz

- Integrar TESS/Kepler/K2 via MAST.
- Calcular métricas de qualidade de trânsito.
- Validar profundidade, SNR, duração, janelas observacionais.
- Adicionar módulo Lightkurve.

### v0.3 — Atmosferas e espectros

- Usar tabela `spectra` do NASA Exoplanet Archive.
- Integrar PSG/ExoMol/HITRAN em módulo separado.
- Criar detectability score para H2O, CO2, CH4, O3.
- Não afirmar bioassinatura sem análise espectral rigorosa.

### v0.4 — RAG científico

- Integrar NASA ADS/arXiv.
- Criar knowledge graph:
  - planeta;
  - estrela;
  - molécula;
  - instrumento;
  - paper;
  - dataset.
- Responder perguntas com citações verificáveis.

### v0.5 — Benchmark multimodal

- Unir tabelas, curvas de luz, espectros e literatura.
- Criar AstroBioBench.
- Submeter dataset/paper de benchmark.

---

## 21. Definition of Done para cada PR

Cada PR deve incluir:

```text
[ ] descrição do objetivo
[ ] testes novos ou atualizados
[ ] documentação atualizada, se aplicável
[ ] nenhuma mudança silenciosa em schema
[ ] manifesto atualizado para novos dados
[ ] exemplo de comando para reproduzir
[ ] riscos/limitações descritos no PR
```

---

## 22. Primeiros commits sugeridos

1. `init: create reproducible python project skeleton`
2. `feat(data): add NASA Exoplanet Archive TAP adapter`
3. `feat(data): add HWC ingestion and matching`
4. `feat(validation): add schemas and unit normalization`
5. `feat(features): add physical metrics engine`
6. `feat(ranking): add heuristic target scoring`
7. `feat(uncertainty): add Monte Carlo propagation`
8. `feat(ml): add baseline models and evaluation`
9. `feat(app): add Streamlit target explorer`
10. `docs: add methodology and preprint draft`

---

## 23. Comando final esperado

O projeto deve terminar com este fluxo funcionando:

```bash
git clone <repo>
cd astrobio-target-intelligence
make setup
make reproduce
make app
```

E gerar:

```text
data/processed/targets_v0.1.parquet
reports/ranked_targets_v0.1.csv
reports/top20_target_cards.md
reports/summary_v0.1.md
reports/ml_baselines.md
reports/explainability.md
reports/uncertainty_analysis.md
paper/preprint_draft.md
```

---

## 24. Frase-guia para o paper

> We present an open, reproducible, uncertainty-aware framework for prioritizing potentially temperate exoplanets around M/K stars for astrobiological and atmospheric follow-up. Our goal is not to infer habitability or life, but to make target prioritization transparent, auditable, and extensible.

---

## 25. Próxima ação imediata

Começar pelo Checkpoint 0 e 1.

Primeiro prompt recomendado para Codex:

```text
Read Goal.md and implement Checkpoint 0 followed by Checkpoint 1. Create a reproducible Python package named astrobio_targets with a CLI, Makefile, tests, and a NASA Exoplanet Archive TAP adapter for pscomppars. Preserve provenance, save the ADQL query, cache raw data, and add smoke tests. Do not implement later checkpoints yet.
```
