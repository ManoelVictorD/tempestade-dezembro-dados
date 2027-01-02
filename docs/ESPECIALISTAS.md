# Especialistas por disciplina: tempestade-dezembro-dados (ESP-01 a ESP-21)

Veredito por especialista em 22/12/2026: PASSA com evidência ou N/A
por superfície inexistente com motivo. Cadeia referência, decisão e
evidência em `docs/AUDITORIA-ESPECIALIZADA.md` e `docs/DESIGN.md`,
amarrada ao HEAD publicado e ao CI ao vivo.

| Especialista | Disciplina | Veredito | Evidência ou motivo |
|---|---|---|---|
| ESP-01 | Produto e requisitos | PASSA | dor do repetição de aviso por município, UF e severidade, produto em `docs/PRODUTO.md`, recortes com fonte e data |
| ESP-02 | Arquitetura de software | PASSA | cálculo, validação, demonstração, ingestão, construção e relatório em módulos, decisão em `docs/architecture.md` e ADR 0001 |
| ESP-03 | UX, UI e design system | PASSA | identidade boletim noturno de tempestade com tokens em `docs/styles.css`, hierarquia e contraste AA, `docs/DESIGN.md` |
| ESP-04 | Front-end | PASSA | painel sem innerHTML, CSP restritiva, estados carregando, vazio e erro, console zero nos 3 viewports |
| ESP-05 | Back-end e API | N/A | sem servidor nem API pública: superfície inexistente, pipeline local e painel estático no Pages |
| ESP-06 | Dados e BI | PASSA | recortes, manifesto e agregados versionados, dicionário em `docs/DICIONARIO-DE-DADOS.md`, contrato em `tests/test_a132_qualidade.py`, frescor até 2027-01-20 |
| ESP-07 | Mobile e PWA | PASSA | painel responsivo desktop, tablet e mobile, toque de 44px, matriz em `docs/MOBILE.md`; app nativo N/A por superfície inexistente |
| ESP-08 | Desktop | N/A | sem aplicativo desktop empacotado: superfície inexistente |
| ESP-09 | IoT e embarcados | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 | Cloud, DevOps e SRE | PASSA | workflows por SHA com actions.lock, SLO em `docs/SLO.md`, rollback em `docs/ROLLBACK.md`, uptime do painel |
| ESP-11 | Segurança ofensiva | PASSA | ingestão adversarial, fuzz, canário A49 plantado sem acesso à URL, TruffleHog e Gitleaks no CI |
| ESP-12 | Segurança defensiva e AppSec | PASSA | CSP, frame-buster, ZAP baseline no painel, Socket, Trivy, Semgrep, CodeQL e dependency review |
| ESP-13 | Privacidade, LGPD e governança de IA Aplicada | PASSA | sem dado pessoal, sem telemetria, demonstração sintética rotulada, `PRIVACY.md` |
| ESP-14 | QA e testes | PASSA | unidade, integração DuckDB contra Polars, fuzz, mutação, coverage com fail_under 90, visual e axe, matriz em `docs/MATRIZ-TESTES.md` |
| ESP-15 | Performance | PASSA | orçamento gzip executável em `scripts/perf-budget.mjs`, `lighthouserc.json`, sem fonte externa |
| ESP-16 | Acessibilidade | PASSA | axe sem critical nem serious, skip link, foco visível, aria-live, alvo de 44px e movimento reduzido |
| ESP-17 | Código limpo e higiene | PASSA | ruff e mypy no CI, pre-commit com ruff, gitleaks e hooks básicos, módulos pequenos |
| ESP-18 | Documentação e DX | PASSA | README com dor, método, reprodução e captura real da interface (`docs/captura-interface.png`, Chromium headless 1440 por 900 em 22/12/2026, idêntica à baseline visual desktop), matriz, design, dicionário, dataset card e runbook |
| ESP-19 | Release e supply chain | PASSA | pins por versão e SHA, actions.lock verificado, SBOM CycloneDX, Dependabot com cooldown de 7 dias |
| ESP-20 | Observabilidade e incidente | PASSA | `INCIDENT-RESPONSE.md`, runbook em `docs/RUNBOOK.md`, uptime e frescor agendados, canário A49 |
| ESP-21 | Dados, ML e IA Aplicada | PASSA | índice com pesos declarados e ajustáveis, cartão do conjunto em `docs/DATASET-CARD.md`, viés da demonstração declarado, humano decide |

## Revalidacao ESP-15 a ESP-21 (22/12/2026, passada das 16:30)

Conferencia ao vivo sobre o HEAD 259ab76e30 (arvore remota, workflows e
check-runs verdes), frente E do lote de 22/12. Correcao aplicada nesta
passada onde faltava, um commit por repo. Veredito sem prova nao conta:
cada linha cita o arquivo ou job conferido.

- ESP-15 Performance: PASSA. `scripts/perf-budget.mjs` no CI, orcamento gzip executavel e `lighthouserc.json`.
- ESP-16 Acessibilidade: PASSA. job axe (acessibilidade) verde no HEAD e `scripts/axe-check.mjs`.
- ESP-17 Codigo limpo e higiene: PASSA. ruff check e python -m mypy src no CI, pre-commit com ruff e gitleaks.
- ESP-18 Documentacao e DX: PASSA. README com exemplo executavel em
  bloco de codigo, SECURITY.md, CHANGELOG.md e CONTRIBUTING.md na raiz
  e `llms.txt` criado nesta passada na raiz do repositorio, com links
  para as paginas em Markdown (baseline A159).
- ESP-19 Release e supply chain: PASSA. `.github/workflows/release.yml` com SBOM SPDX e attestations write, job SBOM (CycloneDX) verde; drill de rollback N/A itemizado sem servico operado.
- ESP-20 Observabilidade e incidente: PASSA. `.github/workflows/uptime.yml`, `docs/SLO.md`, `docs/RUNBOOK.md`, `INCIDENT-RESPONSE.md` e security.txt publicado.
- ESP-21 Dados, ML e IA Aplicada: PASSA em dados: `docs/DATASET-CARD.md`, indice com pesos declarados e ajustaveis, vies da demonstracao declarado e humano decide; sem modelo treinado.

## Revalidação ESP-01 a ESP-07 (23/12/2026, passada das 06:15)

Conferência sobre o HEAD remoto 94a52e551e e correções aplicadas nesta passada, um dono por repo. Veredito sem prova não conta.

- ESP-01 Produto: PASSA. JTBD, North Star e guarda já existiam; árvore de oportunidade e solução (OST) e classificação de Kano como hipótese sem amostra aplicados nesta passada em `docs/PRODUTO.md`. Nenhuma telemetria é coletada.
- ESP-02 Arquitetura: PASSA. `docs/architecture.md` e ADR 0001 conferidos.
- ESP-03 UX/UI: PASSA. `docs/DESIGN.md` com referências adotadas, rejeitadas e anti-referências e identidade própria conferidos.
- ESP-04 Front-end: PASSA. Painel com schema.org, Open Graph, canonical e sitemap já existia; description, Open Graph, canonical e schema.org WebPage aplicados nesta passada em `docs/fontes.html` e `docs/metodologia.html`.
- ESP-05 Back-end/API: N/A justificado. Sem servidor nem API pública, pipeline local e painel estático.
- ESP-06 Dados/BI: PASSA. `docs/DICIONARIO-DE-DADOS.md`, recortes com fonte e data e lacuna declarada conferidos.
- ESP-07 Mobile/PWA: N/A justificado para PWA instalável em `docs/MOBILE.md`, painel de leitura de recorte datado sem uso em tela inicial, sem estado local e sem entrada compartilhada; matriz de larguras conferida.

## Passada ESP-08 a ESP-14 de 2026-12-23 (13:30, frente lote)

Conferencia sobre o HEAD remoto `4c56943016baf3a974d047646ca5f2b0c65371d4` lido ao vivo antes de
editar, com snapshot local identico e diff vazio. Catalogo de boas
praticas, secoes ESP-08 a ESP-14, cruzado pratica a pratica contra a
superficie real: painel estatico de recorte datado de avisos publicos, sem servidor. Veredito sem prova nao conta; N/A so
por superficie inexistente, com o motivo na linha.

| Codigo | Catalogo para decisao | Veredito e evidencia |
|---|---|---|
| ESP-08 Desktop | Electron endurecido e particao de sessao por contexto (inserido em 2026-12-22, documentacao do Electron, session e clearStorageData) | N/A justificado: sem aplicativo desktop empacotado, superficie inexistente |
| ESP-09 IoT/embarcados | Validacao de todo dado de entrada do dispositivo por tamanho, estrutura e conteudo (inserido em 2026-12-22, ETSI EN 303 645, provisao 5.13) | N/A justificado: sem firmware, sensor ou hardware proprio, superficie inexistente |
| ESP-10 Cloud/DevOps/SRE | SLO com orcamento de erro, rollback exercitado e postmortem sem culpa (inserido em 2026-12-22, Google SRE Book, capitulo 15) | PASSA: `docs/SLO.md`, `docs/ROLLBACK.md` e `docs/RUNBOOK.md` conferidos, com postmortem sem culpa registrado onde faltava nesta passada |
| ESP-11 Seguranca ofensiva | Engano de cache web e confusao de caminho pelo caminho real (inserido em 2026-12-22, OWASP Cheat Sheet Series, Web Cache Security) | N/A justificado para engano de cache: sem rota autenticada, sem sessao e sem resposta privada; painel estatico publico |
| ESP-12 Seguranca defensiva/AppSec | DAST ZAP com fail_action e instalacao Python com verificacao de hash onde houver requirements (inserido em 2026-12-22, documentacao oficial do pip, Secure installs) | PASSA: PASSA aplicado nesta passada: `requirements.txt` e `requirements-dev.txt` regenerados com todas as transitivas fixadas e hashes sha256 do PyPI, instalacao no CI com --require-hashes; ZAP com fail_action true conferido |
| ESP-13 Privacidade/LGPD/governanca de IA Aplicada | Plano de comunicacao de incidente com dado pessoal (inserido em 2026-12-22, LGPD artigo 48 e Resolucao CD/ANPD 15/2024) | PASSA aplicado nesta passada em `INCIDENT-RESPONSE.md`: avaliacao de risco, comunicacao em ate tres dias uteis quando o criterio legal se aplicar e registro de todo incidente por no minimo cinco anos; `PRIVACY.md` conferido |
| ESP-14 QA todas as camadas | Teste de confirmacao e de regressao apos correcao de defeito (inserido em 2026-12-22, ISTQB CTFL v4.0, secao 2.2.3) | PASSA aplicado nesta passada em `docs/MATRIZ-TESTES.md`, com conferencia de zero GAP aberto real na matriz |

## ESP-20, runbook no detector endurecido (2026-12-23)

Veredito: aprovado após correção. O `docs/RUNBOOK.md` foi completado
na passada especialistas ESP-15 a ESP-21 de 2026-12-23 com os cinco
temas de operação, subida, saúde, diagnóstico, rollback e escalação,
com comandos e caminhos reais desta stack, preservando o conteúdo
válido anterior. Verificação local pela função `runbook_operacao_ok`
do detector endurecido antes do push, sem tema faltante.

## Passada ESP-08 a ESP-14 de 2027-01-01 (A204)

HEAD base: 6ca5ed483ad37198244ac2e534a407ca994c1f02. Superficie
lida no codigo Python e no painel antes de cada veredito.

- ESP-08 Desktop: N/A. Sem Electron nem aplicativo desktop; a
  entrega e painel web gerado a partir da analise.
- ESP-09 IoT/embarcado: N/A. Nenhum firmware ou sensor proprio; o
  dado vem de aviso oficial agregado, nao de aparelho do projeto.
- ESP-10 Cloud/DevOps/SRE: PASSA. DiRT em docs/SLO.md com cenario
  de fonte indisponivel e artefato com recorte errado.
- ESP-11 Seguranca ofensiva: N/A. Sem conta nem login no painel
  publicado; nao ha mecanismo de bloqueio a testar.
- ESP-12 AppSec: PASSA. Revisao de desenho registrada aqui: a
  decisao de publicar so agregado por municipio, com fonte e data
  em cada fato, foi conferida contra os requisitos de nao expor
  pessoa, de nao transformar repeticao de aviso em previsao e de
  reproduzir o calculo a partir do dado versionado; o desenho
  atende aos tres, sem achado aberto.
- ESP-13 Privacidade/LGPD: N/A. Sem controlador nem operador
  tratando dado pessoal: o insumo e alerta meteorologico agregado
  por municipio, sem titular identificado.
- ESP-14 QA: PASSA. Ramificacoes de classe_repeticao,
  faixa_pressao e variacao_percentual em
  tests/test_a204_ramificacoes.py, com os dois lados de cada
  corte.

## ESP-15 a ESP-21 (2027-01-02)

HEAD base: d32c0a315846d4d67493db2a68761873169762fb. Analise reproduzivel de aviso do INMET com painel estatico: a
passada conferiu pagina por pagina e o ambiente de quem refaz as
contas.

- ESP-15 imagem responsiva: N/A. nenhum img ou picture nas quatro paginas publicadas, os graficos sao desenhados e a captura mora so no README; sem imagem de conteudo, sem srcset.
- ESP-16 titulo por pagina ou vista: PASSA. indice, metodologia, fontes e relatorio ja tinham titulo proprio e descritivo cada um, conferidos um a um no HTML gerado e na fonte.
- ESP-17 excecao nunca ignorada: PASSA. check-links declara o arquivo ilegivel pulado; nenhuma outra captura vazia na varredura do codigo de analise e dos testes.
- ESP-18 ambiente documentado: PASSA. .env.example novo declara a ausencia de variavel de produto e de credencial; protecao de .env entrou no .gitignore que nao tinha nenhuma.
- ESP-19 dependency review: PASSA. dependency review no CI relido, so pull request e fail-on-severity high; nada a mexer.
- ESP-20 alerta acionavel: PASSA. criterio de chamado no SLO pensado para numero errado publicado com cara de fato sobre municipio em alerta.
- ESP-21 esquema de dados de modelo: N/A. estatistica descritiva com DuckDB e Polars sobre aviso publico, sem treino nem inferencia; nao existe esquema de modelo a validar.
