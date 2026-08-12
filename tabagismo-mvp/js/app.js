/* ============================================================
   PI UNIVESP · DRP14 · Turma 003
   Sistema Web para Registro e Análise de Indicadores no
   Grupo de Tabagismo da UBS do Ipiranga - MVP (Front-end)
   ============================================================
   ÍNDICE
   1  Autenticação
     1.1 Login / Logout
     1.2 Sessão
   2  Navegação (troca de telas e menu responsivo)
   3  Renderização geral (helpers de UI)
   4  Dashboard
     4.1 KPIs
     4.2 Gráficos (Chart.js)
     4.3 Últimos atendimentos
   5  Pacientes (CRUD)
   6  Atendimentos (CRUD + filtro)
   7  Usuários (CRUD)
   8  Relatórios (indicadores por período)
   9  Modais e notificações (toast)
   10 Inicialização
   ============================================================ */

'use strict';

/* ============================================================
   BLOCO 1 - AUTENTICAÇÃO
   ============================================================ */

/* 1.1 Login */
document.getElementById('form-login').addEventListener('submit', function (e) {
  e.preventDefault();
  const email = document.getElementById('login-email').value.trim().toLowerCase();
  const senha = document.getElementById('login-senha').value;

  const usuario = db.usuarios.find(u =>
    u.email.toLowerCase() === email && u.senha === senha
  );

  if (!usuario) {
    mostrarToast('E-mail ou senha inválidos. Tente novamente.', true);
    return;
  }

  db.sessao = { id: usuario.id, nome: usuario.nome, email: usuario.email, perfil: usuario.perfil };
  localStorage.setItem(CHAVES.sessao, JSON.stringify(db.sessao));

  document.getElementById('tela-login').classList.add('oculto');
  document.getElementById('app').classList.remove('oculto');

  atualizarUsuarioLogado();
  navegarPara('dashboard');
  mostrarToast(`Bem-vindo(a), ${usuario.nome.split(' ')[0]}! 👋`);
});

/* 1.2 Logout */
document.getElementById('btn-sair').addEventListener('click', function () {
  abrirConfirmacao('Sair do sistema', 'Deseja realmente encerrar a sessão?', function () {
    db.sessao = null;
    localStorage.removeItem(CHAVES.sessao);
    location.reload();
  });
});

/* 1.2.1 Atualiza as informações do usuário logado na sidebar */
function atualizarUsuarioLogado() {
  const u = db.sessao;
  if (!u) return;
  document.getElementById('nome-usuario').textContent = u.nome;
  document.getElementById('perfil-usuario').textContent = u.perfil;
  document.getElementById('avatar-usuario').textContent = u.nome.charAt(0).toUpperCase();
}

/* Fim bloco 1 - Autenticação */

/* ============================================================
   BLOCO 2 - NAVEGAÇÃO (TELAS)
   ============================================================ */
const mapTitulos = {
  dashboard: 'Dashboard',
  pacientes: 'Pacientes',
  atendimentos: 'Atendimentos',
  usuarios: 'Usuários',
  relatorios: 'Relatórios'
};

document.querySelectorAll('.nav-item').forEach(botao => {
  botao.addEventListener('click', function () {
    navegarPara(this.dataset.tela);
  });
});

document.getElementById('btn-menu').addEventListener('click', function () {
  document.getElementById('sidebar').classList.toggle('aberta');
});

/* 2.1 Troca a tela ativa */
function navegarPara(tela) {
  document.querySelectorAll('.nav-item').forEach(b => {
    b.classList.toggle('ativo', b.dataset.tela === tela);
  });
  document.querySelectorAll('.tela').forEach(s => {
    s.classList.add('oculto');
  });
  document.getElementById('tela-' + tela).classList.remove('oculto');
  document.getElementById('titulo-tela').textContent = mapTitulos[tela] || tela;
  document.getElementById('sidebar').classList.remove('aberta');

  // Renderiza o conteúdo conforme a tela
  if (tela === 'dashboard') renderDashboard();
  if (tela === 'pacientes') renderPacientes();
  if (tela === 'atendimentos') renderAtendimentos();
  if (tela === 'usuarios') renderUsuarios();
  if (tela === 'relatorios') renderRelatorios();
}

/* Fim bloco 2 - Navegação */

/* ============================================================
   BLOCO 3 - HELPERS DE UI / RENDERIZAÇÃO GERAL
   ============================================================ */

/* 3.1 Tag de fase do tratamento */
function tagFase(fase) {
  const mapa = {
    '1 - Preparação': 'tag-cinza',
    '2 - Ação': 'tag-verde',
    '3 - Manutenção': 'tag-verde',
    'Concluído': 'tag-verde'
  };
  return `<span class="tag ${mapa[fase] || 'tag-cinza'}">${fase}</span>`;
}

/* 3.2 Retorna o nome de um paciente pelo id */
function nomePaciente(id) {
  const p = db.pacientes.find(p => p.id === id);
  return p ? p.nome : '—';
}

/* 3.3 Retorna o último atendimento de um paciente */
function ultimoAtendimento(pacienteId) {
  const lista = db.atendimentos
    .filter(a => a.pacienteId === pacienteId)
    .sort((a, b) => b.data.localeCompare(a.data));
  return lista[0] || null;
}

/* 3.4 Data de hoje em formato ISO */
function hojeISO() {
  const d = new Date();
  return d.toISOString().split('T')[0];
}

/* Fim bloco 3 - Helpers */

/* ============================================================
   BLOCO 4 - DASHBOARD
   ============================================================ */

let graficoEvolucao = null;
let graficoFases = null;

function renderDashboard() {
  document.getElementById('data-hoje').textContent = formatarDataExtenso(hojeISO());
  renderKpis();
  renderGraficoEvolucao();
  renderGraficoFases();
  renderUltimosAtendimentos();
}

/* 4.1 Indicadores (KPIs) */
function renderKpis() {
  const pacientes = db.pacientes.length;
  const atendimentos = db.atendimentos.length;

  // Reuniões do grupo: semanas desde o início do projeto
  const dataInicio = new Date('2026-02-20');
  const semanas = Math.floor((new Date() - dataInicio) / (7 * 24 * 60 * 60 * 1000));
  const reunioes = Math.max(semanas, 1);

  // Abstinência: pacientes cujo último atendimento tem 0 cigarros/dia
  const ultimos = db.pacientes.map(p => ultimoAtendimento(p.id)).filter(Boolean);
  const abstinentes = ultimos.filter(a => a.cigarrosDia === 0).length;
  const taxaAbstinencia = ultimos.length ? Math.round((abstinentes / ultimos.length) * 100) : 0;

  document.getElementById('kpi-pacientes').textContent = pacientes;
  document.getElementById('kpi-atendimentos').textContent = atendimentos;
  document.getElementById('kpi-abstinencia').textContent = taxaAbstinencia + '%';
  document.getElementById('kpi-reunioes').textContent = reunioes;
}

/* 4.2 Gráfico: evolução média de cigarros/dia por reunião */
function renderGraficoEvolucao() {
  const ctx = document.getElementById('grafico-evolucao');

  // Agrupa as datas únicas dos atendimentos (em ordem)
  const datas = [...new Set(db.atendimentos.map(a => a.data))].sort();

  const medias = datas.map(data => {
    const ats = db.atendimentos.filter(a => a.data === data);
    return Math.round((ats.reduce((s, a) => s + a.cigarrosDia, 0) / ats.length) * 10) / 10;
  });

  const labels = datas.map(d => formatarDataExtenso(d));

  if (graficoEvolucao) graficoEvolucao.destroy();
  graficoEvolucao = new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [{
        label: 'Cigarros/dia (média do grupo)',
        data: medias,
        borderColor: '#16a34a',
        backgroundColor: 'rgba(22, 163, 74, 0.12)',
        fill: true,
        tension: 0.35,
        pointBackgroundColor: '#166534',
        pointRadius: 5
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { beginAtZero: true, title: { display: true, text: 'Cigarros/dia' } },
        x: { ticks: { maxRotation: 0 } }
      }
    }
  });
}

/* 4.3 Gráfico: distribuição por fase do tratamento */
function renderGraficoFases() {
  const ctx = document.getElementById('grafico-fases');
  const fases = ['1 - Preparação', '2 - Ação', '3 - Manutenção', 'Concluído'];

  const contagem = fases.map(f =>
    db.pacientes.filter(p => {
      const ult = ultimoAtendimento(p.id);
      return ult && ult.fase === f;
    }).length
  );

  if (graficoFases) graficoFases.destroy();
  graficoFases = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: fases,
      datasets: [{
        data: contagem,
        backgroundColor: ['#94a3b8', '#22c55e', '#16a34a', '#14532d'],
        borderWidth: 3,
        borderColor: '#ffffff'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { position: 'bottom' } }
    }
  });
}

/* 4.4 Tabela: últimos atendimentos */
function renderUltimosAtendimentos() {
  const tbody = document.getElementById('tabela-ultimos-atendimentos');
  const ultimos = db.atendimentos
    .slice()
    .sort((a, b) => b.data.localeCompare(a.data))
    .slice(0, 6);

  tbody.innerHTML = ultimos.map(a => `
    <tr>
      <td>${nomePaciente(a.pacienteId)}</td>
      <td>${formatarData(a.data)}</td>
      <td><strong>${a.cigarrosDia}</strong></td>
      <td>${tagFase(a.fase)}</td>
      <td>${a.obs || '—'}</td>
    </tr>
  `).join('');
}

/* Fim bloco 4 - Dashboard */

/* ============================================================
   BLOCO 5 - PACIENTES (CRUD)
   ============================================================ */

document.getElementById('btn-novo-paciente').addEventListener('click', abrirFormPaciente);
document.getElementById('btn-cancelar-paciente').addEventListener('click', fecharFormPaciente);
document.getElementById('form-paciente').addEventListener('submit', salvarPaciente);
document.getElementById('busca-paciente').addEventListener('input', renderPacientes);

function renderPacientes() {
  const busca = document.getElementById('busca-paciente').value.toLowerCase().trim();
  const tbody = document.getElementById('tabela-pacientes');
  const vazio = document.getElementById('vazio-pacientes');

  let lista = db.pacientes.slice();
  if (busca) {
    lista = lista.filter(p =>
      p.nome.toLowerCase().includes(busca) ||
      (p.cpf || '').includes(busca) ||
      (p.rg || '').includes(busca)
    );
  }

  lista.sort((a, b) => a.nome.localeCompare(b.nome));

  tbody.innerHTML = lista.map(p => {
    const ult = ultimoAtendimento(p.id);
    return `
    <tr>
      <td><strong>${p.nome}</strong></td>
      <td>${formatarData(p.nascimento)}</td>
      <td>${formatarData(p.ingresso)}</td>
      <td>${ult ? tagFase(ult.fase) : '<span class="tag tag-cinza">Sem registro</span>'}</td>
      <td>${ult ? ult.cigarrosDia : '—'}</td>
      <td>
        <button class="btn-acao" title="Editar" onclick="editarPaciente(${p.id})">✏️</button>
        <button class="btn-acao excluir" title="Excluir" onclick="excluirPaciente(${p.id})">🗑️</button>
      </td>
    </tr>`;
  }).join('');

  vazio.classList.toggle('oculto', lista.length > 0);
  document.getElementById('vazio-pacientes').textContent = 'Nenhum paciente encontrado.';
}

/* 5.1 Abre o formulário (novo ou edição) */
function abrirFormPaciente(paciente) {
  const painel = document.getElementById('painel-form-paciente');
  painel.classList.remove('oculto');
  document.getElementById('titulo-form-paciente').textContent = paciente ? 'Editar paciente' : 'Novo paciente';
  document.getElementById('form-paciente').reset();

  if (paciente) {
    document.getElementById('paciente-id').value = paciente.id;
    document.getElementById('pac-nome').value = paciente.nome;
    document.getElementById('pac-nascimento').value = paciente.nascimento;
    document.getElementById('pac-sexo').value = paciente.sexo;
    document.getElementById('pac-telefone').value = paciente.telefone || '';
    document.getElementById('pac-cpf').value = paciente.cpf || '';
    document.getElementById('pac-rg').value = paciente.rg || '';
    document.getElementById('pac-endereco').value = paciente.endereco || '';
    document.getElementById('pac-ingresso').value = paciente.ingresso || '';
    document.getElementById('pac-obs').value = paciente.obs || '';
  }

  painel.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function fecharFormPaciente() {
  document.getElementById('painel-form-paciente').classList.add('oculto');
}

function editarPaciente(id) {
  const p = db.pacientes.find(p => p.id === id);
  if (p) abrirFormPaciente(p);
}

function excluirPaciente(id) {
  const p = db.pacientes.find(p => p.id === id);
  if (!p) return;
  abrirConfirmacao(
    'Excluir paciente',
    `Deseja excluir <strong>${p.nome}</strong> e todos os seus atendimentos?`,
    function () {
      db.pacientes = db.pacientes.filter(x => x.id !== id);
      db.atendimentos = db.atendimentos.filter(a => a.pacienteId !== id);
      salvarDados(CHAVES.pacientes, db.pacientes);
      salvarDados(CHAVES.atendimentos, db.atendimentos);
      renderPacientes();
      mostrarToast('Paciente excluído com sucesso.');
    }
  );
}

/* 5.2 Salva (novo ou edição) */
function salvarPaciente(e) {
  e.preventDefault();
  const id = document.getElementById('paciente-id').value;

  const dados = {
    nome: document.getElementById('pac-nome').value.trim(),
    nascimento: document.getElementById('pac-nascimento').value,
    sexo: document.getElementById('pac-sexo').value,
    telefone: document.getElementById('pac-telefone').value.trim(),
    cpf: document.getElementById('pac-cpf').value.trim(),
    rg: document.getElementById('pac-rg').value.trim(),
    endereco: document.getElementById('pac-endereco').value.trim(),
    ingresso: document.getElementById('pac-ingresso').value || hojeISO(),
    obs: document.getElementById('pac-obs').value.trim()
  };

  if (!dados.nome || !dados.nascimento) {
    mostrarToast('Preencha os campos obrigatórios.', true);
    return;
  }

  if (id) {
    const idx = db.pacientes.findIndex(p => p.id === +id);
    if (idx !== -1) db.pacientes[idx] = { ...db.pacientes[idx], ...dados };
    mostrarToast('Paciente atualizado com sucesso.');
  } else {
    db.pacientes.push({ id: proximoId(db.pacientes), ...dados });
    mostrarToast('Paciente cadastrado com sucesso.');
  }

  salvarDados(CHAVES.pacientes, db.pacientes);
  fecharFormPaciente();
  renderPacientes();
}

/* Fim bloco 5 - Pacientes */

/* ============================================================
   BLOCO 6 - ATENDIMENTOS (CRUD + FILTRO)
   ============================================================ */

document.getElementById('btn-novo-atendimento').addEventListener('click', abrirFormAtendimento);
document.getElementById('btn-cancelar-atendimento').addEventListener('click', fecharFormAtendimento);
document.getElementById('form-atendimento').addEventListener('submit', salvarAtendimento);
document.getElementById('filtro-fase').addEventListener('change', renderAtendimentos);

function renderAtendimentos() {
  const filtro = document.getElementById('filtro-fase').value;
  const tbody = document.getElementById('tabela-atendimentos');
  const vazio = document.getElementById('vazio-atendimentos');

  let lista = db.atendimentos.slice();
  if (filtro) lista = lista.filter(a => a.fase === filtro);

  lista.sort((a, b) => b.data.localeCompare(a.data) || a.pacienteId - b.pacienteId);

  tbody.innerHTML = lista.map(a => `
    <tr>
      <td><strong>${nomePaciente(a.pacienteId)}</strong></td>
      <td>${formatarData(a.data)}</td>
      <td>${a.cigarrosDia}</td>
      <td>${tagFase(a.fase)}</td>
      <td>${a.fagerstrom}</td>
      <td>${a.peso ? a.peso + ' kg' : '—'}</td>
      <td>
        <button class="btn-acao excluir" title="Excluir" onclick="excluirAtendimento(${a.id})">🗑️</button>
      </td>
    </tr>
  `).join('');

  vazio.classList.toggle('oculto', lista.length > 0);
}

/* 6.1 Abre o formulário de novo atendimento */
function abrirFormAtendimento() {
  const painel = document.getElementById('painel-form-atendimento');
  const select = document.getElementById('atend-paciente');

  select.innerHTML = '<option value="">— selecione —</option>' +
    db.pacientes.map(p => `<option value="${p.id}">${p.nome}</option>`).join('');

  document.getElementById('form-atendimento').reset();
  document.getElementById('atend-data').value = hojeISO();
  painel.classList.remove('oculto');
  painel.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function fecharFormAtendimento() {
  document.getElementById('painel-form-atendimento').classList.add('oculto');
}

function excluirAtendimento(id) {
  abrirConfirmacao('Excluir atendimento', 'Deseja excluir este atendimento?', function () {
    db.atendimentos = db.atendimentos.filter(a => a.id !== id);
    salvarDados(CHAVES.atendimentos, db.atendimentos);
    renderAtendimentos();
    mostrarToast('Atendimento excluído.');
  });
}

/* 6.2 Salva um novo atendimento */
function salvarAtendimento(e) {
  e.preventDefault();
  const pacienteId = +document.getElementById('atend-paciente').value;

  if (!pacienteId) {
    mostrarToast('Selecione um paciente.', true);
    return;
  }

  const novo = {
    id: proximoId(db.atendimentos),
    pacienteId,
    data: document.getElementById('atend-data').value,
    cigarrosDia: +document.getElementById('atend-cigarros').value,
    fase: document.getElementById('atend-fase').value,
    fagerstrom: document.getElementById('atend-fagerstrom').value,
    peso: document.getElementById('atend-peso').value ? +document.getElementById('atend-peso').value : null,
    obs: document.getElementById('atend-obs').value.trim()
  };

  db.atendimentos.push(novo);
  salvarDados(CHAVES.atendimentos, db.atendimentos);
  fecharFormAtendimento();
  renderAtendimentos();
  mostrarToast('Atendimento registrado com sucesso.');
}

/* Fim bloco 6 - Atendimentos */

/* ============================================================
   BLOCO 7 - USUÁRIOS (CRUD)
   ============================================================ */

document.getElementById('btn-novo-usuario').addEventListener('click', abrirFormUsuario);
document.getElementById('btn-cancelar-usuario').addEventListener('click', fecharFormUsuario);
document.getElementById('form-usuario').addEventListener('submit', salvarUsuario);

function renderUsuarios() {
  const tbody = document.getElementById('tabela-usuarios');
  tbody.innerHTML = db.usuarios.map(u => `
    <tr>
      <td><strong>${u.nome}</strong> ${u.id === db.sessao.id ? '<span class="tag tag-verde">Você</span>' : ''}</td>
      <td>${u.email}</td>
      <td>${u.perfil}</td>
      <td>
        <button class="btn-acao" title="Editar" onclick="editarUsuario(${u.id})">✏️</button>
        <button class="btn-acao excluir" title="Excluir" onclick="excluirUsuario(${u.id})">🗑️</button>
      </td>
    </tr>
  `).join('');
}

function abrirFormUsuario(usuario) {
  const painel = document.getElementById('painel-form-usuario');
  document.getElementById('form-usuario').reset();
  document.getElementById('usuario-id').value = usuario ? usuario.id : '';
  document.getElementById('usu-nome').value = usuario ? usuario.nome : '';
  document.getElementById('usu-email').value = usuario ? usuario.email : '';
  document.getElementById('usu-perfil').value = usuario ? usuario.perfil : 'Farmacêutico(a)';
  document.getElementById('usu-senha').value = usuario ? usuario.senha : '';
  document.querySelector('#painel-form-usuario h3').textContent = usuario ? 'Editar usuário' : 'Novo usuário';
  painel.classList.remove('oculto');
  painel.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function fecharFormUsuario() {
  document.getElementById('painel-form-usuario').classList.add('oculto');
}

function editarUsuario(id) {
  const u = db.usuarios.find(u => u.id === id);
  if (u) abrirFormUsuario(u);
}

function excluirUsuario(id) {
  if (id === db.sessao.id) {
    mostrarToast('Você não pode excluir o próprio usuário.', true);
    return;
  }
  const u = db.usuarios.find(u => u.id === id);
  abrirConfirmacao('Excluir usuário', `Deseja excluir <strong>${u.nome}</strong>?`, function () {
    db.usuarios = db.usuarios.filter(x => x.id !== id);
    salvarDados(CHAVES.usuarios, db.usuarios);
    renderUsuarios();
    mostrarToast('Usuário excluído.');
  });
}

function salvarUsuario(e) {
  e.preventDefault();
  const id = document.getElementById('usuario-id').value;
  const dados = {
    nome: document.getElementById('usu-nome').value.trim(),
    email: document.getElementById('usu-email').value.trim(),
    perfil: document.getElementById('usu-perfil').value,
    senha: document.getElementById('usu-senha').value
  };

  if (!dados.nome || !dados.email || !dados.senha) {
    mostrarToast('Preencha todos os campos obrigatórios.', true);
    return;
  }

  if (id) {
    const idx = db.usuarios.findIndex(u => u.id === +id);
    if (idx !== -1) db.usuarios[idx] = { ...db.usuarios[idx], ...dados };
    mostrarToast('Usuário atualizado.');
  } else {
    db.usuarios.push({ id: proximoId(db.usuarios), ...dados });
    mostrarToast('Usuário cadastrado.');
  }

  salvarDados(CHAVES.usuarios, db.usuarios);
  fecharFormUsuario();
  renderUsuarios();
  if (db.sessao && id && +id === db.sessao.id) atualizarUsuarioLogado();
}

/* Fim bloco 7 - Usuários */

/* ============================================================
   BLOCO 8 - RELATÓRIOS (INDICADORES POR PERÍODO)
   ============================================================ */

document.getElementById('btn-gerar-relatorio').addEventListener('click', gerarRelatorio);
document.getElementById('btn-imprimir').addEventListener('click', function () { window.print(); });

function renderRelatorios() {
  // Preenche as datas padrão: últimos 60 dias
  if (!document.getElementById('rel-inicio').value) {
    const fim = new Date();
    const ini = new Date();
    ini.setDate(ini.getDate() - 60);
    document.getElementById('rel-inicio').value = ini.toISOString().split('T')[0];
    document.getElementById('rel-fim').value = fim.toISOString().split('T')[0];
  }
}

function gerarRelatorio() {
  const inicio = document.getElementById('rel-inicio').value;
  const fim = document.getElementById('rel-fim').value;

  if (!inicio || !fim || inicio > fim) {
    mostrarToast('Informe um período válido.', true);
    return;
  }

  // Atendimentos no período
  const atendimentosPeriodo = db.atendimentos.filter(a => a.data >= inicio && a.data <= fim);

  // Pacientes com ao menos um atendimento no período
  const idsPacientes = [...new Set(atendimentosPeriodo.map(a => a.pacienteId))];
  const pacientesPeriodo = db.pacientes.filter(p => idsPacientes.includes(p.id));

  // Abstinência no período
  const ultimosPeriodo = atendimentosPeriodo
    .slice()
    .sort((a, b) => b.data.localeCompare(a.data));
  const ultimosPorPaciente = {};
  ultimosPeriodo.forEach(a => {
    if (!ultimosPorPaciente[a.pacienteId]) ultimosPorPaciente[a.pacienteId] = a;
  });
  const listaUltimos = Object.values(ultimosPorPaciente);
  const abstinentes = listaUltimos.filter(a => a.cigarrosDia === 0).length;
  const taxaAbstinencia = listaUltimos.length ? Math.round((abstinentes / listaUltimos.length) * 100) : 0;

  document.getElementById('rel-total-pacientes').textContent = pacientesPeriodo.length;
  document.getElementById('rel-total-atendimentos').textContent = atendimentosPeriodo.length;
  document.getElementById('rel-abstinencia').textContent = taxaAbstinencia + '%';

  // Redução média: primeiro vs último cigarro/dia de cada paciente no período
  let totalReducao = 0;
  let pacientesComReducao = 0;

  const linhas = pacientesPeriodo.map(p => {
    const ats = atendimentosPeriodo
      .filter(a => a.pacienteId === p.id)
      .sort((a, b) => a.data.localeCompare(b.data));

    const primeiro = ats[0].cigarrosDia;
    const ultimo = ats[ats.length - 1].cigarrosDia;
    const reducao = primeiro - ultimo;

    if (reducao > 0) { totalReducao += reducao; pacientesComReducao++; }

    let situacao;
    if (ultimo === 0) situacao = '<span class="tag tag-verde">Abstinente</span>';
    else if (reducao > 0) situacao = '<span class="tag tag-verde">Em redução</span>';
    else if (reducao === 0) situacao = '<span class="tag tag-cinza">Estável</span>';
    else situacao = '<span class="tag tag-vermelho">Aumento</span>';

    return `
      <tr>
        <td><strong>${p.nome}</strong></td>
        <td>${primeiro}</td>
        <td>${ultimo}</td>
        <td>${reducao > 0 ? '−' + reducao : reducao === 0 ? '0' : '+' + Math.abs(reducao)}</td>
        <td>${situacao}</td>
      </tr>`;
  }).join('');

  const reducaoMedia = pacientesComReducao
    ? Math.round((totalReducao / pacientesComReducao) * 10) / 10
    : 0;
  document.getElementById('rel-reducao').textContent = '−' + reducaoMedia + ' cig/dia';

  document.getElementById('tabela-relatorio').innerHTML = linhas;
  document.getElementById('resultado-relatorio').classList.remove('oculto');

  mostrarToast('Relatório gerado com sucesso!');
}

/* Fim bloco 8 - Relatórios */

/* ============================================================
   BLOCO 9 - MODAL DE CONFIRMAÇÃO E TOAST
   ============================================================ */

let acaoConfirmacao = null;

function abrirConfirmacao(titulo, texto, aoConfirmar) {
  document.getElementById('confirmacao-titulo').textContent = titulo;
  document.getElementById('confirmacao-texto').innerHTML = texto;
  document.getElementById('modal-confirmacao').classList.remove('oculto');
  acaoConfirmacao = aoConfirmar;
}

document.getElementById('btn-confirmar-sim').addEventListener('click', function () {
  document.getElementById('modal-confirmacao').classList.add('oculto');
  if (acaoConfirmacao) acaoConfirmacao();
  acaoConfirmacao = null;
});

document.getElementById('btn-confirmar-nao').addEventListener('click', function () {
  document.getElementById('modal-confirmacao').classList.add('oculto');
  acaoConfirmacao = null;
});

/* 9.1 Toast de notificação */
let toastTimer = null;
function mostrarToast(mensagem, erro) {
  const toast = document.getElementById('toast');
  toast.textContent = mensagem;
  toast.classList.toggle('erro', !!erro);
  toast.classList.remove('oculto');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.add('oculto'), 3000);
}

/* Fim bloco 9 - Modais e toast */

/* ============================================================
   BLOCO 10 - INICIALIZAÇÃO
   ============================================================ */

/* 10.1 Se já houver sessão ativa, entra direto no app */
(function init() {
  document.getElementById('data-hoje').textContent = formatarDataExtenso(hojeISO());

  if (db.sessao) {
    document.getElementById('tela-login').classList.add('oculto');
    document.getElementById('app').classList.remove('oculto');
    atualizarUsuarioLogado();
    navegarPara('dashboard');
  }
})();

/* Fim bloco 10 - Inicialização */

/* ============================================================
   ÍNDICE GERAL
   1  Autenticação
     1.1 Login / Logout
     1.2 Sessão
   2  Navegação (troca de telas e menu responsivo)
   3  Renderização geral (helpers de UI)
   4  Dashboard
     4.1 KPIs
     4.2 Gráficos (Chart.js)
     4.3 Últimos atendimentos
   5  Pacientes (CRUD)
   6  Atendimentos (CRUD + filtro)
   7  Usuários (CRUD)
   8  Relatórios (indicadores por período)
   9  Modais e notificações (toast)
   10 Inicialização
   ============================================================ */
