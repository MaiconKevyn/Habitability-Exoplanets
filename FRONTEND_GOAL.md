# AstroBio Target Intelligence UI

Documento: `FRONTEND_GOAL.md`

## Objetivo

Criar uma interface web profissional, rápida e sofisticada para apresentar, explorar e explicar o ranking de alvos exoplanetários do projeto **Habitability-Exoplanets**.

A UI deve funcionar como um produto científico interativo: parte observatório, parte painel de missão, parte atlas de exoplanetas. O usuário deve conseguir entender quais candidatos são mais promissores, por que foram ranqueados assim, quais incertezas existem e como os resultados foram gerados.

O frontend não deve ser apenas uma landing page. A primeira tela deve entregar a experiência principal: exploração real dos alvos, filtros, visualizações e explicabilidade científica.

## Inspiração

Referências visuais e funcionais:

- [The Extrasolar Planets Encyclopaedia](https://exoplanet.eu/) para inspiração de catálogo científico, exploração por dados e densidade informacional.
- [NASA Eyes on Exoplanets](https://science.nasa.gov/exoplanets/eyes-on-exoplanets-web/) para inspiração de experiência imersiva, navegação astronômica e visualização espacial.
- Interfaces de missão científica, painéis de instrumentação, mapas estelares, espectros, órbitas e visualizações de observabilidade.

A inspiração deve ser conceitual. Não copiar layout, identidade visual ou componentes de nenhum site.

## Posicionamento Da UI

A interface deve comunicar:

- rigor científico;
- sofisticação visual;
- clareza de ranking;
- transparência metodológica;
- incerteza e qualidade dos dados;
- foco em priorização de alvos para follow-up, não em alegações de vida ou habitabilidade confirmada.

Mensagem central:

> Um atlas interativo para priorizar exoplanetas potencialmente interessantes para estudos astrobiológicos e atmosféricos, com ranking explicável, visualização científica e rastreabilidade dos dados.

## Stack Recomendada

### Base

- **Next.js 15** com App Router.
- **React 19**.
- **TypeScript** em modo estrito.
- **Tailwind CSS v4** com tokens via CSS variables.
- **shadcn/ui + Radix UI** para componentes acessíveis e consistentes.
- **Lucide React** para ícones funcionais.

### Visualização E Renderização

- **Three.js + React Three Fiber + Drei** para visualizações 3D, starfield, órbitas e contexto espacial.
- **TanStack Table + TanStack Virtual** para tabelas grandes, filtros e exploração eficiente.
- **Apache Arrow** ou JSON otimizado para artefatos de dados prontos para frontend.
- **duckdb-wasm** somente se houver necessidade real de consultas analíticas no navegador.
- **Observable Plot**, **ECharts** ou **D3** para gráficos científicos. Escolher uma estratégia principal para evitar fragmentação.

### Animação

- **Motion** ou **Framer Motion** para transições de interface.
- Animações baseadas em `transform` e `opacity`.
- Suporte obrigatório a `prefers-reduced-motion`.
- WebGL carregado sob demanda para evitar penalizar a primeira renderização.

### Qualidade

- **Vitest** para testes unitários.
- **React Testing Library** para componentes.
- **Playwright** para fluxos principais, screenshots e validação visual.
- **Lighthouse CI** ou verificação local de Web Vitals.
- **Zod** para validação de schemas carregados no frontend.

## Arquitetura De Dados

O pipeline Python continua sendo a fonte de verdade científica.

O frontend deve consumir artefatos gerados pelo backend/pipeline, sem recalcular score científico no navegador por padrão.

Estrutura recomendada:

```text
frontend/
  app/
  components/
  lib/
  public/
    data/
      targets_v0.1.json
      targets_v0.1.arrow
      manifest.json
  tests/

scripts/
  export_frontend_data.py
```

O `manifest.json` deve conter:

- versão do dataset;
- data de geração;
- commit ou versão do pipeline;
- caminho dos artefatos de origem;
- número de alvos;
- colunas disponíveis;
- checksums;
- avisos metodológicos.

Campos mínimos para a UI:

- identificador do alvo;
- nome do planeta;
- nome da estrela;
- classe espectral;
- distância;
- raio planetário;
- massa ou massa mínima, quando disponível;
- período orbital;
- fluxo incidente ou proxy;
- score final;
- componentes do score;
- flags de qualidade;
- justificativa resumida;
- fontes ou origem dos dados;
- nível de incerteza ou completude.

## Princípios De Design

### Linguagem Visual

Tema: **astronomia científica premium**.

Direção visual:

- fundo principal em carvão espacial, não preto puro;
- painéis escuros com bordas finas e baixo contraste;
- acentos em ciano espectral, âmbar instrumental, branco frio e violeta contido;
- grades sutis de coordenadas;
- linhas orbitais;
- marcadores estelares;
- espectros e barras de sinal;
- aparência de painel científico, não de página promocional genérica.

Evitar:

- gradientes roxo-azulados genéricos dominando a UI;
- esferas decorativas, blobs, orbs ou bokeh;
- hero estático com texto em card;
- excesso de cards grandes sem função;
- linguagem visual de landing page SaaS.

### Tipografia

Recomendação:

- **IBM Plex Sans** para interface e textos.
- **IBM Plex Mono** para números, coordenadas, scores, IDs e métricas.

Regras:

- números com alinhamento tabular;
- hierarquia compacta;
- títulos grandes apenas em áreas realmente hero;
- tabelas e painéis com texto denso, legível e estável;
- evitar texto que dependa de escala baseada na largura da viewport.

### Componentes

Componentes iniciais:

- `AppShell`
- `TopNav`
- `DataStatusBar`
- `TargetExplorer`
- `TargetRankTable`
- `FilterPanel`
- `ScoreBreakdown`
- `UncertaintyBar`
- `TargetCard`
- `QualityFlagList`
- `CandidateFunnelChart`
- `StellarScene3D`
- `OrbitMiniMap`
- `MethodologyPanel`
- `DatasetManifest`
- `ExportButton`

Cards devem usar raio de borda contido, idealmente até `8px`.

## Arquitetura De Informação

### 1. Mission Overview

Tela inicial com experiência real, não marketing.

Deve mostrar:

- total de alvos avaliados;
- top candidatos;
- distribuição por classe estelar;
- distribuição de score;
- status do dataset;
- entrada direta para o explorador.

Pode incluir uma cena 3D leve e interativa, desde que carregue rápido e não atrapalhe a leitura.

### 2. Target Explorer

Área principal de exploração.

Funcionalidades:

- tabela ranqueada;
- filtros por classe estelar, distância, score, raio, período e qualidade dos dados;
- ordenação multi-coluna;
- busca por nome;
- seleção de candidatos;
- exportação CSV/JSON;
- estado de filtros refletido na URL.

### 3. Target Detail

Página ou painel lateral por candidato.

Deve mostrar:

- resumo do planeta e estrela;
- score final e componentes;
- explicação do ranking;
- incertezas;
- dados ausentes;
- visual orbital simples;
- comparação com candidatos similares;
- notas metodológicas.

### 4. Stellar Neighborhood

Visualização espacial opcional, carregada sob demanda.

Objetivo:

- mostrar distância relativa;
- destacar top candidatos;
- permitir inspeção visual;
- evitar transformar a interface em decoração sem valor científico.

### 5. Candidate Funnel

Visualização do funil de seleção:

```text
Catálogo bruto
  -> filtros físicos
  -> filtros de qualidade
  -> candidatos temperados
  -> ranking final
  -> shortlist para follow-up
```

Essa tela ajuda a explicar por que determinados objetos entram ou saem da shortlist.

### 6. Uncertainty & Data Quality

Área dedicada à confiabilidade.

Deve mostrar:

- campos ausentes;
- proxies usados;
- flags de qualidade;
- sensibilidade do score;
- limites do modelo;
- diferença entre ranking operacional e conclusão científica.

### 7. Methodology

Documentação navegável dentro da UI.

Deve explicar:

- origem dos dados;
- critérios de seleção;
- cálculo do score;
- limitações;
- como reproduzir os artefatos;
- versão do pipeline;
- referência aos arquivos gerados pelo projeto.

## Uso De IA Generativa

IA Generativa não deve participar do score científico no MVP da UI.

Uso aceitável em fase futura:

- assistente de leitura metodológica;
- explicação em linguagem natural de um candidato;
- busca semântica em notas, papers e documentação;
- resumo de literatura com citações;
- geração de narrativas para apresentação.

Restrições:

- não alterar ranking;
- não inferir habitabilidade;
- não inventar evidências;
- sempre separar conteúdo gerado por IA de dados do pipeline;
- exigir citações ou referência documental quando usado para literatura.

## Performance

Metas mínimas:

- LCP abaixo de `2.5s`;
- INP abaixo de `200ms`;
- CLS abaixo de `0.1`;
- Lighthouse Performance acima de `90` nas rotas principais;
- Lighthouse Accessibility acima de `90`;
- tabela fluida com centenas de alvos agora e preparada para milhares;
- rota 3D carregada por code splitting;
- bundle inicial abaixo de `250 KB gzip`, excluindo chunks 3D carregados sob demanda;
- 60 FPS em desktop moderno;
- fallback aceitável em mobile e GPUs fracas.

Estratégias:

- gerar dados frontend-friendly no pipeline;
- evitar parsing pesado no primeiro carregamento;
- virtualizar tabelas;
- memoizar filtros;
- lazy-load de WebGL;
- usar server components quando fizer sentido;
- usar client components apenas para interatividade real;
- evitar animações que forcem layout.

## Acessibilidade

Obrigatório:

- navegação completa por teclado;
- contraste WCAG AA;
- foco visível;
- labels em filtros e inputs;
- tabelas acessíveis;
- alternativa 2D para visualizações 3D;
- suporte a `prefers-reduced-motion`;
- não depender apenas de cor para indicar score, classe ou risco;
- textos metodológicos claros sobre incerteza.

## Critérios De Aceite

A primeira versão profissional da UI deve cumprir:

- carregar dados reais gerados pelo pipeline atual;
- mostrar ranking e filtros sem recalcular a ciência no frontend;
- apresentar pelo menos uma visualização científica além da tabela;
- ter página ou painel de detalhe do alvo;
- expor versão e metadados do dataset;
- distinguir claramente dados, inferência, score e limitações;
- funcionar bem em desktop e mobile;
- passar em build, lint e testes básicos;
- atingir metas mínimas de Lighthouse;
- não fazer alegações de vida, habitabilidade confirmada ou validação astrobiológica definitiva.

Comandos esperados no futuro:

```bash
npm run lint
npm run test
npm run build
npx playwright test
```

## Plano De Implementação

### Fase 0 - Decisão De Produto

Escolher oficialmente:

- manter Streamlit como ferramenta interna de diagnóstico;
- criar uma nova aplicação `frontend/` com Next.js para apresentação profissional;
- definir formato dos artefatos exportados para UI.

Recomendação: criar `frontend/` em Next.js e manter Streamlit para análise rápida.

### Fase 1 - Exportação De Dados

Criar script:

```text
scripts/export_frontend_data.py
```

Responsabilidades:

- ler `reports/ranked_targets_v0.1.csv`;
- validar colunas obrigatórias;
- gerar JSON/Arrow otimizado;
- gerar `manifest.json`;
- falhar de forma explícita se o relatório estiver ausente ou inconsistente.

### Fase 2 - Design System

Criar:

- tokens de cor;
- tokens de espaçamento;
- tipografia;
- tema claro/escuro, se necessário;
- componentes base;
- estados de loading, erro, vazio e dataset desatualizado.

### Fase 3 - Explorer

Implementar:

- tabela virtualizada;
- filtros principais;
- busca;
- ordenação;
- badges de qualidade;
- score visual;
- persistência de filtros na URL.

### Fase 4 - Target Detail

Implementar:

- painel lateral ou rota dedicada;
- breakdown do score;
- comparação com top candidatos;
- explicação metodológica curta;
- flags de qualidade;
- mini visual orbital.

### Fase 5 - Visualização Imersiva

Implementar uma cena 3D sob demanda:

- starfield controlado;
- marcadores por candidato;
- seleção de alvo;
- câmera suave;
- fallback 2D;
- verificação por screenshot em desktop e mobile.

### Fase 6 - Metodologia E Reprodutibilidade

Implementar:

- página de metodologia;
- status do dataset;
- versão do pipeline;
- links para artefatos;
- explicação dos limites científicos.

### Fase 7 - Polimento E Performance

Executar:

- Lighthouse;
- Playwright;
- revisão visual desktop/mobile;
- auditoria de acessibilidade;
- análise de bundle;
- validação de WebGL;
- ajuste fino de animações.

## Riscos

- WebGL virar decoração cara sem valor científico.
- UI parecer marketing em vez de ferramenta científica.
- Frontend recalcular ou reinterpretar score de modo inconsistente com o pipeline.
- Animações prejudicarem performance.
- Linguagem visual exagerar conclusões científicas.
- Dados ausentes serem escondidos em vez de explicitados.
- Bundle crescer demais com bibliotecas de visualização redundantes.

## Fora De Escopo Inicial

- Reescrever o pipeline científico em JavaScript.
- Usar IA Generativa para decidir ranking.
- Fazer alegações de detecção de vida.
- Simular órbitas com precisão astrofísica completa.
- Criar sistema de autenticação.
- Criar backend novo sem necessidade.
- Agendamento real de observações em telescópios.

## Próximo Passo Recomendado

Criar a pasta `frontend/` com Next.js, TypeScript e Tailwind, mantendo a aplicação Streamlit atual como painel interno.

Primeira entrega concreta:

```text
frontend/
  app/
  components/
  lib/data/
  public/data/
```

Com o primeiro fluxo:

```text
pipeline Python -> ranked_targets_v0.1.csv -> export_frontend_data.py -> manifest.json + targets.json -> Next.js UI
```

Esse caminho preserva o rigor científico do projeto e permite construir uma apresentação visual de alto nível, rápida, interativa e adequada para demonstração pública.
