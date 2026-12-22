# Design

## Identidade
Boletim noturno de tempestade: céu claro #eef1f6, tinta #17203a, noite #1d2440,
violeta de nuvem carregada #5b2ea6, relâmpago #e8a00c e azul de chuva #2f6fb2.
Serifada editorial (Georgia) nos títulos e números grandes, Verdana no texto,
sem fonte externa para o painel abrir rápido em rede móvel. Nenhuma paleta de
outro projeto do programa é reutilizada; o objeto assinatura é a linha do
tempo de dois dias com a seta de variação e a incógnita da sobreposição.

## Referências consideradas
- Henry Desroches, Ines Cherif, Bruno Arizio, Luis Bizarro, David Heckhoff,
  ITom, Naresh Khatri e Jay Perry: estudados como repertório de direção de arte
  editorial, hierarquia tipográfica e grade assimétrica. Adotado: número-herói
  com fonte colada, cabeçalho noturno de boletim e leitura em linha do tempo.
  Rejeitado: movimento decorativo sem função e texto pequeno sobre imagem.
- GSAP ScrollTrigger e Lenis: avaliados e rejeitados para este painel de dados;
  rolagem nativa e chuva diagonal em CSS entregam o movimento com peso mínimo
  e respeito a movimento reduzido.
- Three.js e OGL: rejeitados; cena 3D não explica repetição municipal de
  aviso e pesaria no celular de quem consulta em campo.
- Skills oil-ui, superdesign-skill, ui-craft e designtaste: repertório de
  acabamento; a regra interna do programa prevalece sobre qualquer skill
  externa. Sem licença de código de terceiros: nenhuma linha externa copiada.

## Anti-referências
Grade genérica de cartões iguais recolordida, termômetro lateral do modelo de
dados do lote anterior, ícone decorativo sem dado, número grande sem fonte e
data, e qualquer padrão visual repetido de projeto irmão. A estrutura aqui é
cabeçalho noturno com chuva animada, linha do tempo 20 para 21/12 e ranking
abaixo, diferente do boletim editorial com termômetro do modelo.

## Layout e movimento
Cabeçalho noturno com chuva diagonal em CSS (desligada com
prefers-reduced-motion); linha do tempo com os dois dias publicados, a seta de
variação de menos 58,34% e o cartão tracejado da sobreposição não publicada;
tabela de ranking com barra de índice por linha e detalhe ao tocar ou teclar
Enter. Movimento curto e funcional.

## Responsividade e orçamento
Matriz de larguras 320, 390, 430, 768, 1024, 1280, 1440 e 1920 px conferida
por captura e gate automatizado; alvo de toque mínimo de 44 px; nenhuma ação
essencial depende de hover; zoom de 200% sem perda; margens pareadas e
alinhamento conferidos nas capturas. Orçamento: JavaScript inicial até 200 KB
gzip, CSS até 50 KB gzip, sem fonte externa, sem imagem pesada. Gate executável
em scripts/perf-budget.mjs. Sem JavaScript, o relatório em report/index.html
entrega os mesmos fatos.

## Stack
HTML, CSS e JavaScript puros justificados comparando a alternativa moderna: o
painel é leitura de dado estático gerado pelo pipeline Python; Astro ou Vite
adicionariam build e dependência sem ganho de leitura, GSAP e Lenis trariam
peso para movimento que o CSS resolve, e o orçamento de celular fica muito
abaixo do teto. A regra não é teto criativo: a identidade vem da linha do
tempo, da chuva e da tipografia.
