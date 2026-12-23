# Produto

Para jornalista, defesa civil municipal e quem planeja obra, evento e viagem
no verão. A pergunta que o produto responde: onde o aviso de tempestade do
INMET se repete em dezembro, com que fonte, de que data e com o que ainda
falta publicar. Fora de escopo: previsão do tempo e decisão operacional de
defesa civil.

## Produto, persona e métricas (ESP-01)

Jobs-to-be-done (JTBD): Quando o alerta de tempestade sai, quero saber em
quais municípios ele insiste dia após dia, por UF e severidade, com fonte e
data por número, para priorizar prevenção, cobertura jornalística e
planejamento sem chutar pelo total do dia.

Métrica North Star: consultas em que a pessoa lê os dois totais publicados, a
variação derivada e o ranking de repetição com a lacuna da sobreposição
declarada, saindo com uma prioridade defensável.

Métrica de guarda: nenhum número sem fonte, data e recorte declarados;
município sem dado publicado aparece como falta de publicação, nunca como
risco zero, e variação de total nunca é vendida como repetição.

Critério de aceite: fluxo principal funciona como documentado, com estados de
erro claros, acessível por teclado com foco visível e movimento reduzido, e
regressão coberta por teste automatizado no CI.

## Árvore de oportunidade e solução (OST)

Resultado desejado: prioridade defensável de prevenção e cobertura onde o aviso de tempestade se repete em dezembro. Oportunidades: total do dia sem repetição por município, lacuna de sobreposição escondida e número sem fonte ou data. Soluções entregues: ranking de repetição por município, UF e severidade, dois totais publicados com variação derivada e lacuna declarada. Experimento de validação: conferir um município do ranking contra a fonte e a data citadas antes de priorizar.

## Classificação de Kano (hipótese, sem amostra)

Hipótese sem amostra coletada, a validar com quem usa: básico, fonte, data e recorte em cada número; desempenho, ranking de repetição legível em minutos; encantamento, páginas de metodologia e fontes abertas para auditoria. Nenhuma telemetria é coletada, então a classificação não é medição.

### Tabela de Kano nas cinco classes

O parágrafo acima resume três itens; a tabela abaixo completa a
classificação nas cinco classes da baseline A158. A segunda classe
é chamada aqui de Unidimensional, sinônimo de Desempenho, nome usado
na A158 e no grupo A desta passada. Origem declarada: hipótese a
partir das funcionalidades reais documentadas no README e neste
arquivo, sem amostra de leitores, sem telemetria e sem nenhum
coeficiente de satisfação ou de insatisfação inventado. Regra de
lançamento: funcionalidade Obrigatória incompleta reprova o
lançamento. Item Indiferente ou Reversa não entra no produto sem
justificativa registrada.

| Funcionalidade | Classe | Justificativa |
|---|---|---|
| Fonte, data e recorte declarados em cada número, com município sem dado publicado como falta de publicação, nunca como risco zero | Obrigatória | Sem procedência e sem lacuna declarada, o ranking viraria chute com aparência de dado, contra a métrica de guarda. |
| Separação entre total do dia e repetição por município, sem vender variação de total como repetição | Obrigatória | Queda de total não prova que o mesmo lugar saiu do alerta; confundir os dois é o erro central que o produto existe para evitar. |
| Demonstração sintética rotulada como demonstração em toda linha, nunca como fato sobre município real | Obrigatória | Enquanto o microdado municipal não é publicado, misturar série sintética com fato destruiria a defesa de qualquer prioridade tirada do painel. |
| Ranking de repetição por município, UF e severidade, legível em minutos | Unidimensional | Quanto mais direto o ranking, mais rápida a prioridade de prevenção e de cobertura; ranking opaco devolve a pessoa ao total do dia. |
| Índice de pressão por município com pesos declarados e ajustáveis no painel | Unidimensional | A utilidade cresce com a transparência dos pesos; peso escondido faria a classe de repetição parecer veredito em vez de critério. |
| Páginas de metodologia e de fontes abertas para auditoria | Atrativa | Quem só queria o ranking ganha caminho para conferir cada número na fonte e na data citadas antes de priorizar. |
| Notebook reproduzível e conferência de cada agregado em dois motores independentes, DuckDB e Polars | Atrativa | Reproduzir a análise inteira e ver divergência reprovar a construção é prova além do painel pronto. |
| Relatório sem JavaScript ao lado do painel interativo | Indiferente | Para quem usa o painel interativo, a versão estática não muda a leitura; ela só importa onde JavaScript não roda. |
| Exportação em Parquet ao lado do CSV | Indiferente | Quem lê no navegador ou em planilha não ganha nada com o segundo formato; ele serve ao fluxo de análise de dados. |
| Previsão do tempo e recomendação operacional automática para defesa civil | Reversa | Está fora de escopo declarado: decidir operação com recorte datado e lacuna de sobreposição criaria risco justamente onde o produto pede cautela. |
