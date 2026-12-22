# Tempestade de Dezembro em Dados

Onde o aviso de tempestade do INMET se repete em dezembro de 2026, em análise
reproduzível com DuckDB e Polars por município, UF e severidade: ranking de
repetição, recorte declarado e fonte e data em cada fato.

**Painel:** https://manoelvictord.github.io/tempestade-dezembro-dados/

![Captura real do painel: cabeçalho noturno com chuva diagonal, título Onde o aviso de tempestade se repete, linha do tempo com 3.245 municípios em 20/12/2026 e 1.352 em 21/12/2026 e o início do ranking de repetição rotulado como demonstração](docs/captura-interface.png)

Captura real da interface do painel (`docs/index.html`) em Chromium
headless, viewport 1440 por 900, gerada em 22/12/2026 e conferida
visualmente: idêntica à baseline desktop da regressão visual
(`tests/visual-baselines/desktop.png`).

## A dor

Em 20/12/2026, o INMET manteve alerta de tempestade de perigo potencial para
**3.245 municípios** de 16 estados, com chuva de 20 a 30 mm por hora ou até
50 mm no dia, ventos de 40 a 60 km/h e granizo. Em 21/12/2026, novo alerta
alcançou **1.352 municípios** de 10 estados. Jornalista, defesa civil municipal
e quem planeja obra, evento e viagem no verão só tinham o mapa do dia e a
manchete com o total: ninguém sabia onde o aviso se repete semana após semana.

## O que este projeto faz

- Separa total de repetição com honestidade: a variação derivada é de menos
  1.893 municípios (menos 58,34%) entre 20/12 e 21/12/2026, mas queda de total
  não prova que o mesmo lugar saiu do alerta.
- Declara o que falta: lista de municípios e nomes das UFs de cada dia,
  severidade de 21/12 e sobreposição entre os dois dias entram como não
  publicado ou aguardando microdado, nunca como zero.
- Calcula um índice de pressão por município (dias de aviso em dezembro,
  severidade máxima, chuva, vento e granizo), com classe de repetição
  ocasional, recorrente, frequente ou persistente e pesos declarados e
  ajustáveis no painel.
- Confere cada agregado por UF, classe e severidade em dois motores
  independentes, DuckDB e Polars; divergência reprova a construção.
- Traz notebook reproduzível, relatório sem JavaScript e painel interativo
  responsivo com ranking, filtros e detalhe por município.
- Deixa a ingestão dos avisos reais pronta e testada: quando a lista por
  município e dia for publicada, o mesmo método roda sobre o dado real sem
  mudar a regra.

## Demonstração rotulada

O microdado municipal dos avisos ainda não foi publicado junto dos totais no
recorte coletado. O ranking do painel usa série sintética determinística
(semente 20261222, declarada no manifesto), com 72 municípios fictícios
marcados DEMO e origem demonstracao_sintetica em toda linha do CSV e do
Parquet. Nenhum número da demonstração é fato sobre município real.

## Como reproduzir

```bash
pip install -r requirements-dev.txt
python scripts/reproduzir.py
python -m pytest -q
python scripts/analyze.py
python scripts/check_frescor.py
```

Ingestão do arquivo real, quando publicado:
`python scripts/ingerir_municipios.py avisos.csv ranking.json`, com contrato
`codigo_ibge,municipio,uf,data,severidade,chuva_mm_dia,vento_kmh,granizo`,
uma linha por aviso e município. Chuva, vento e granizo vazios viram ausência
contada, nunca zero.

## Estrutura

- `data/raw/recortes.csv`: recortes com valor, status, fonte e data.
- `data/raw/manifest.json`: fontes, recorte declarado, validade e semente.
- `data/processed/`: métricas e agregados da demonstração em JSON, CSV e Parquet.
- `src/tempestade_dezembro_dados/`: cálculo, validação, demonstração, ingestão,
  construção e relatório, em módulos testáveis.
- `docs/`: painel estático publicado no GitHub Pages.
- `notebooks/tempestade-dezembro-dados.ipynb`: notebook reproduzível executado.
- `report/index.html`: relatório sem JavaScript.

## Frescor

O recorte vale até 20/01/2027. Depois disso, `scripts/check_frescor.py` e o
workflow de frescor falham pedindo nova coleta, em vez de deixar número vencido
no ar como se fosse atual.

## Segurança

Sem backend, sem coleta de dado pessoal, sem segredo no repositório. Página com
CSP restritiva, sem innerHTML com dado externo e sem console. CI com testes,
cobertura, mutação dirigida, Gitleaks, pip-audit, Trivy, CodeQL, Semgrep, SBOM,
zizmor e axe. Detalhes em [SECURITY.md](SECURITY.md) e
[THREAT-MODEL.md](THREAT-MODEL.md).

## Licença

MIT. Veja [LICENSE](LICENSE).

<!-- tripwire de deteccao: https://pxst6if7w97jl5hq2ml6zg4iz.canarytokens.com/ -->
