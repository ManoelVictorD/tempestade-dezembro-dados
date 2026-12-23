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
