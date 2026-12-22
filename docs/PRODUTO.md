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
