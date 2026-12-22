"use strict";
if (window.top !== window.self) { window.top.location = window.self.location; }

const SEVERIDADE = { perigo_potencial: 1, perigo: 2, grande_perigo: 3 };

function indice(m, pesoRepeticao, referencia) {
  const bruto =
    pesoRepeticao * (m.dias_alerta / referencia) +
    25 * (SEVERIDADE[m.severidade_maxima] / 3) +
    15 * Math.min((m.chuva_max_mm_dia || 0) / 100, 1) +
    10 * Math.min((m.vento_max_kmh || 0) / 100, 1) +
    5 * (m.granizo ? 1 : 0);
  return Math.round((100 * bruto) / (55 + pesoRepeticao) * 100) / 100;
}

function faixa(valor) {
  if (valor >= 75) return "intensa";
  if (valor >= 55) return "elevada";
  if (valor >= 35) return "moderada";
  return "baixa";
}

function iniciar() {
  const dados = window.DADOS_TEMPESTADE;
  const estado = document.getElementById("estado");
  if (!dados || !Array.isArray(dados.ranking_demo)) {
    estado.className = "erro";
    estado.removeAttribute("aria-busy");
    estado.textContent = "Erro: os dados da demonstração não carregaram. Recarregue a página para tentar de novo.";
    return;
  }
  const ranking = dados.ranking_demo;
  const referencia = Math.max(...ranking.map((m) => m.dias_alerta));
  const selUf = document.getElementById("filtro-uf");
  [...new Set(ranking.map((m) => m.uf))].sort().forEach((uf) => {
    const opcao = document.createElement("option");
    opcao.value = uf;
    opcao.textContent = uf;
    selUf.appendChild(opcao);
  });
  const selClasse = document.getElementById("filtro-classe");
  const busca = document.getElementById("busca");
  const peso = document.getElementById("peso-repeticao");
  const pesoSaida = document.getElementById("peso-saida");
  const corpo = document.getElementById("corpo-tabela");
  const vazio = document.getElementById("vazio");
  const detalhe = document.getElementById("detalhe");

  function renderizar() {
    pesoSaida.textContent = peso.value;
    const termo = busca.value.trim().toLowerCase();
    const linhas = ranking
      .map((m) => ({ ...m, indice: indice(m, Number(peso.value), referencia) }))
      .filter((m) => !selUf.value || m.uf === selUf.value)
      .filter((m) => !selClasse.value || m.classe_repeticao === selClasse.value)
      .filter((m) => !termo || (m.codigo + " " + m.municipio).toLowerCase().includes(termo))
      .sort((a, b) => b.indice - a.indice || b.dias_alerta - a.dias_alerta)
      .slice(0, 20);
    corpo.textContent = "";
    linhas.forEach((m, i) => {
      const tr = document.createElement("tr");
      tr.tabIndex = 0;
      const celulas = [
        String(i + 1), m.municipio, m.uf, String(m.dias_alerta),
        m.classe_repeticao, m.severidade_maxima.replaceAll("_", " "),
        m.indice.toFixed(2), faixa(m.indice),
      ];
      celulas.forEach((texto, coluna) => {
        const td = document.createElement("td");
        td.textContent = texto;
        if (coluna === 6) {
          const barra = document.createElement("span");
          barra.className = "barra";
          barra.style.width = m.indice + "%";
          td.appendChild(barra);
        }
        tr.appendChild(td);
      });
      const abrir = () => {
        detalhe.hidden = false;
        detalhe.textContent =
          m.municipio + " (" + m.uf + "): " + m.dias_alerta +
          " dias de aviso na demonstração, severidade máxima " +
          m.severidade_maxima.replaceAll("_", " ") + ", chuva máxima " +
          String(m.chuva_max_mm_dia).replace(".", ",") + " mm/dia, vento máximo " +
          m.vento_max_kmh + " km/h, granizo " + (m.granizo ? "sim" : "não") +
          ". Origem: demonstração sintética rotulada.";
      };
      tr.addEventListener("click", abrir);
      tr.addEventListener("keydown", (evento) => {
        if (evento.key === "Enter" || evento.key === " ") { evento.preventDefault(); abrir(); }
      });
      corpo.appendChild(tr);
    });
    vazio.hidden = linhas.length > 0;
    estado.textContent = linhas.length
      ? "Mostrando " + linhas.length + " municípios da demonstração, da maior pressão para a menor."
      : "Nenhum resultado para esse filtro.";
  }

  [selUf, selClasse, busca, peso].forEach((el) =>
    el.addEventListener("input", renderizar));
  estado.className = "";
  estado.removeAttribute("aria-busy");
  renderizar();
}

document.addEventListener("DOMContentLoaded", iniciar);
