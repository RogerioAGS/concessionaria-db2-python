type StatusVeiculo = "DISPONIVEL" | "RESERVADO" | "VENDIDO";

interface Veiculo {
  placa: string;
  chassi: string;
  marca: string;
  modelo: string;
  ano: number;
  preco: number;
  status: StatusVeiculo;
}

const STORAGE_KEY = "concessionaria_db2_veiculos";

const DADOS_INICIAIS: Veiculo[] = [
  { placa: "ABC1D23", chassi: "9BWZZZ377VT004251", marca: "TOYOTA", modelo: "COROLLA XEI", ano: 2024, preco: 148900, status: "DISPONIVEL" },
  { placa: "XYZ9K88", chassi: "9BG116GW04C400001", marca: "CHEVROLET", modelo: "ONIX PREMIER", ano: 2023, preco: 98500, status: "RESERVADO" }
];

function carregarVeiculos(): Veiculo[] {
  const salvo = localStorage.getItem(STORAGE_KEY);
  if (!salvo) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(DADOS_INICIAIS));
    return [...DADOS_INICIAIS];
  }
  return JSON.parse(salvo) as Veiculo[];
}

function salvarVeiculos(lista: Veiculo[]): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(lista));
}

function normalizarTexto(valor: string): string {
  return valor.trim().toUpperCase();
}

function converterPreco(valor: string): number {
  const limpo = valor.trim().replace(/\./g, "").replace(",", ".");
  return Number(limpo);
}

function formatarBRL(valor: number): string {
  return valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}

function validarVeiculo(v: Veiculo, existentes: Veiculo[]): string | null {
  if (v.placa.length < 7 || v.placa.length > 8) return "A placa deve ter entre 7 e 8 caracteres.";
  if (existentes.some((item) => item.placa === v.placa)) return `Já existe um veículo cadastrado com a placa ${v.placa}.`;
  if (v.chassi.length !== 17) return "O chassi deve ter exatamente 17 caracteres.";
  if (!v.marca || !v.modelo) return "Marca e modelo são obrigatórios.";
  if (Number.isNaN(v.ano) || v.ano < 1900 || v.ano > 2030) return "O ano deve estar entre 1900 e 2030.";
  if (Number.isNaN(v.preco) || v.preco <= 0) return "O preço deve ser maior que zero.";
  return null;
}

let veiculos: Veiculo[] = carregarVeiculos();

const form = document.getElementById("form-veiculo") as HTMLFormElement;
const inputPlaca = document.getElementById("placa") as HTMLInputElement;
const inputChassi = document.getElementById("chassi") as HTMLInputElement;
const chassiCount = document.getElementById("chassi-count") as HTMLElement;
const inputMarca = document.getElementById("marca") as HTMLInputElement;
const inputModelo = document.getElementById("modelo") as HTMLInputElement;
const inputAno = document.getElementById("ano") as HTMLInputElement;
const inputPreco = document.getElementById("preco") as HTMLInputElement;
const selectStatus = document.getElementById("status") as HTMLSelectElement;
const feedback = document.getElementById("feedback") as HTMLDivElement;
const filtroBusca = document.getElementById("filtro-busca") as HTMLInputElement;
const filtroMarca = document.getElementById("filtro-marca") as HTMLSelectElement;
const filtroStatus = document.getElementById("filtro-status") as HTMLSelectElement;
const tbody = document.getElementById("tabela-veiculos") as HTMLTableSectionElement;
const estadoVazio = document.getElementById("estado-vazio") as HTMLParagraphElement;

function exibirFeedback(mensagem: string, tipo: "success" | "error"): void {
  feedback.textContent = mensagem;
  feedback.className = `feedback ${tipo}`;
}

function atualizarKPIs(): void {
  (document.getElementById("kpi-total") as HTMLElement).textContent = String(veiculos.length);
  (document.getElementById("kpi-disponivel") as HTMLElement).textContent = String(veiculos.filter((v) => v.status === "DISPONIVEL").length);
  (document.getElementById("kpi-reservado") as HTMLElement).textContent = String(veiculos.filter((v) => v.status === "RESERVADO").length);
  (document.getElementById("kpi-vendido") as HTMLElement).textContent = String(veiculos.filter((v) => v.status === "VENDIDO").length);
}

function atualizarFiltroMarcas(): void {
  const atual = filtroMarca.value;
  const marcas = Array.from(new Set(veiculos.map((v) => v.marca))).sort();
  filtroMarca.innerHTML = `<option value="">Todas as marcas</option>`;
  for (const marca of marcas) {
    const opt = document.createElement("option");
    opt.value = marca;
    opt.textContent = marca;
    filtroMarca.appendChild(opt);
  }
  filtroMarca.value = atual;
}

function renderizarTabela(): void {
  const termo = normalizarTexto(filtroBusca.value);
  const marca = filtroMarca.value;
  const status = filtroStatus.value;

  const filtrados = veiculos.filter((v) => {
    const bateBusca = !termo || v.placa.includes(termo) || v.modelo.includes(termo);
    const bateMarca = !marca || v.marca === marca;
    const bateStatus = !status || v.status === status;
    return bateBusca && bateMarca && bateStatus;
  });

  tbody.innerHTML = "";
  estadoVazio.classList.toggle("hidden", filtrados.length > 0);

  for (const v of filtrados) {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${v.placa}</strong></td>
      <td>${v.marca} ${v.modelo}</td>
      <td>${v.ano}</td>
      <td>${formatarBRL(v.preco)}</td>
      <td>
        <select data-placa="${v.placa}" class="select-status-linha">
          <option value="DISPONIVEL" ${v.status === "DISPONIVEL" ? "selected" : ""}>DISPONIVEL</option>
          <option value="RESERVADO" ${v.status === "RESERVADO" ? "selected" : ""}>RESERVADO</option>
          <option value="VENDIDO" ${v.status === "VENDIDO" ? "selected" : ""}>VENDIDO</option>
        </select>
      </td>
      <td><button class="btn btn-danger" data-delete="${v.placa}">Excluir</button></td>
    `;
    tbody.appendChild(tr);
  }

  tbody.querySelectorAll(".select-status-linha").forEach((el) => {
    el.addEventListener("change", (event) => {
      const target = event.target as HTMLSelectElement;
      const placa = target.dataset.placa;
      const novoStatus = target.value as StatusVeiculo;
      veiculos = veiculos.map((v) => (v.placa === placa ? { ...v, status: novoStatus } : v));
      salvarVeiculos(veiculos);
      atualizarKPIs();
    });
  });

  tbody.querySelectorAll("[data-delete]").forEach((el) => {
    el.addEventListener("click", (event) => {
      const target = event.target as HTMLButtonElement;
      const placa = target.dataset.delete;
      veiculos = veiculos.filter((v) => v.placa !== placa);
      salvarVeiculos(veiculos);
      atualizarKPIs();
      atualizarFiltroMarcas();
      renderizarTabela();
    });
  });
}

inputChassi.addEventListener("input", () => {
  chassiCount.textContent = `${inputChassi.value.trim().length}/17`;
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const novo: Veiculo = {
    placa: normalizarTexto(inputPlaca.value),
    chassi: normalizarTexto(inputChassi.value),
    marca: normalizarTexto(inputMarca.value),
    modelo: normalizarTexto(inputModelo.value),
    ano: Number(inputAno.value),
    preco: converterPreco(inputPreco.value),
    status: selectStatus.value as StatusVeiculo
  };

  const erro = validarVeiculo(novo, veiculos);
  if (erro) {
    exibirFeedback(erro, "error");
    return;
  }

  veiculos.unshift(novo);
  salvarVeiculos(veiculos);
  form.reset();
  chassiCount.textContent = "0/17";
  exibirFeedback(`Veículo ${novo.placa} cadastrado com sucesso.`, "success");
  atualizarKPIs();
  atualizarFiltroMarcas();
  renderizarTabela();
});

[filtroBusca, filtroMarca, filtroStatus].forEach((el) => {
  el.addEventListener("input", renderizarTabela);
  el.addEventListener("change", renderizarTabela);
});

atualizarKPIs();
atualizarFiltroMarcas();
renderizarTabela();
