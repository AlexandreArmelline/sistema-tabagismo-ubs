/* ============================================================
   BLOCO 1 - DADOS DE DEMONSTRAÇÃO (SEED)
   ============================================================
   Este arquivo contém:
   1.1 Usuários iniciais (login demo)
   1.2 Pacientes de exemplo
   1.3 Atendimentos de exemplo
   1.4 Chaves de armazenamento (LocalStorage)
   1.5 Funções de persistência (carregar/salvar)
   ============================================================ */

/* 1.1 Usuários iniciais */
const USUARIOS_INICIAIS = [
  {
    id: 1,
    nome: 'Alexandre Sakai',
    email: 'admin@ubs.gov.br',
    senha: 'admin123',
    perfil: 'Administrador(a)'
  },
  {
    id: 2,
    nome: 'Dra. Ana Farmacêutica',
    email: 'farmaceutica@ubs.gov.br',
    senha: 'ubs123',
    perfil: 'Farmacêutico(a)'
  }
];

/* 1.2 Pacientes de exemplo (grupo de tabagismo da UBS Ipiranga) */
const PACIENTES_INICIAIS = [
  {
    id: 1,
    nome: 'Maria Aparecida dos Santos',
    nascimento: '1965-03-12',
    sexo: 'Feminino',
    telefone: '(11) 98234-1100',
    cpf: '123.456.789-01',
    rg: '12.345.678-9',
    endereco: 'Rua Vicente da Costa, 289 - Ipiranga, São Paulo/SP',
    ingresso: '2026-02-20',
    obs: 'Fumante há 32 anos. Ingressou na 1ª reunião do grupo.'
  },
  {
    id: 2,
    nome: 'José Carlos Ferreira',
    nascimento: '1958-07-25',
    sexo: 'Masculino',
    telefone: '(11) 97765-4321',
    cpf: '987.654.321-00',
    rg: '98.765.432-1',
    endereco: 'Rua Silva Bueno, 450 - Ipiranga, São Paulo/SP',
    ingresso: '2026-02-20',
    obs: 'Hipertenso. Reduziu bastante o consumo nas últimas semanas.'
  },
  {
    id: 3,
    nome: 'Antônia Rodrigues Lima',
    nascimento: '1971-11-02',
    sexo: 'Feminino',
    telefone: '(11) 96321-8877',
    cpf: '456.789.123-22',
    rg: '45.678.912-3',
    endereco: 'Av. do Estado, 1200 - Ipiranga, São Paulo/SP',
    ingresso: '2026-02-27',
    obs: 'Já tentou parar 2 vezes. Muito motivada.'
  },
  {
    id: 4,
    nome: 'Roberto Almeida Pinto',
    nascimento: '1962-01-30',
    sexo: 'Masculino',
    telefone: '(11) 95544-9988',
    cpf: '321.654.987-44',
    rg: '32.165.498-7',
    endereco: 'Rua Bom Pastor, 800 - Ipiranga, São Paulo/SP',
    ingresso: '2026-03-06',
    obs: 'Diabetes tipo 2. Acompanhamento médico regular.'
  },
  {
    id: 5,
    nome: 'Sônia Pereira Gomes',
    nascimento: '1968-09-14',
    sexo: 'Feminino',
    telefone: '(11) 98877-2211',
    cpf: '159.753.486-33',
    rg: '15.975.348-6',
    endereco: 'Rua Agostinho Gomes, 315 - Ipiranga, São Paulo/SP',
    ingresso: '2026-03-13',
    obs: 'Iniciou tratamento com adesivo de nicotina.'
  }
];

/* 1.3 Atendimentos de exemplo (evolução dos indicadores) */
const ATENDIMENTOS_INICIAIS = [
  { id: 1, pacienteId: 1, data: '2026-02-20', cigarrosDia: 30, fase: '1 - Preparação', fagerstrom: 'Alta', peso: 72.5, obs: 'Avaliação inicial.' },
  { id: 2, pacienteId: 1, data: '2026-02-27', cigarrosDia: 25, fase: '1 - Preparação', fagerstrom: 'Moderada', peso: 72.8, obs: 'Reduziu 5 cigarros/dia.' },
  { id: 3, pacienteId: 1, data: '2026-03-06', cigarrosDia: 18, fase: '2 - Ação', fagerstrom: 'Moderada', peso: 73.0, obs: 'Iniciou fase de ação.' },
  { id: 4, pacienteId: 1, data: '2026-03-20', cigarrosDia: 10, fase: '2 - Ação', fagerstrom: 'Baixa', peso: 73.4, obs: 'Boa evolução.' },
  { id: 5, pacienteId: 1, data: '2026-04-10', cigarrosDia: 5, fase: '2 - Ação', fagerstrom: 'Baixa', peso: 73.9, obs: 'Quase atingindo a meta.' },

  { id: 6, pacienteId: 2, data: '2026-02-20', cigarrosDia: 40, fase: '1 - Preparação', fagerstrom: 'Muito alta', peso: 88.0, obs: 'Avaliação inicial.' },
  { id: 7, pacienteId: 2, data: '2026-02-27', cigarrosDia: 35, fase: '1 - Preparação', fagerstrom: 'Alta', peso: 88.2, obs: 'Início do acompanhamento.' },
  { id: 8, pacienteId: 2, data: '2026-03-06', cigarrosDia: 28, fase: '2 - Ação', fagerstrom: 'Moderada', peso: 88.5, obs: 'Redução progressiva.' },
  { id: 9, pacienteId: 2, data: '2026-03-20', cigarrosDia: 20, fase: '2 - Ação', fagerstrom: 'Moderada', peso: 88.1, obs: 'Bom desempenho.' },
  { id: 10, pacienteId: 2, data: '2026-04-10', cigarrosDia: 12, fase: '3 - Manutenção', fagerstrom: 'Baixa', peso: 87.6, obs: 'Em manutenção.' },

  { id: 11, pacienteId: 3, data: '2026-02-27', cigarrosDia: 22, fase: '1 - Preparação', fagerstrom: 'Moderada', peso: 64.0, obs: 'Avaliação inicial.' },
  { id: 12, pacienteId: 3, data: '2026-03-06', cigarrosDia: 15, fase: '2 - Ação', fagerstrom: 'Moderada', peso: 64.3, obs: 'Reduziu com adesivo.' },
  { id: 13, pacienteId: 3, data: '2026-03-20', cigarrosDia: 8, fase: '2 - Ação', fagerstrom: 'Baixa', peso: 64.8, obs: 'Ótima evolução.' },
  { id: 14, pacienteId: 3, data: '2026-04-10', cigarrosDia: 0, fase: 'Concluído', fagerstrom: 'Baixa', peso: 65.2, obs: 'Abstinência! 🎉' },

  { id: 15, pacienteId: 4, data: '2026-03-06', cigarrosDia: 35, fase: '1 - Preparação', fagerstrom: 'Alta', peso: 91.0, obs: 'Avaliação inicial.' },
  { id: 16, pacienteId: 4, data: '2026-03-20', cigarrosDia: 30, fase: '1 - Preparação', fagerstrom: 'Alta', peso: 91.2, obs: 'Acompanhamento.' },
  { id: 17, pacienteId: 4, data: '2026-04-10', cigarrosDia: 22, fase: '2 - Ação', fagerstrom: 'Moderada', peso: 90.8, obs: 'Iniciou ação.' },

  { id: 18, pacienteId: 5, data: '2026-03-13', cigarrosDia: 18, fase: '1 - Preparação', fagerstrom: 'Moderada', peso: 70.0, obs: 'Avaliação inicial.' },
  { id: 19, pacienteId: 5, data: '2026-03-27', cigarrosDia: 10, fase: '2 - Ação', fagerstrom: 'Baixa', peso: 70.4, obs: 'Redução com adesivo.' },
  { id: 20, pacienteId: 5, data: '2026-04-10', cigarrosDia: 3, fase: '2 - Ação', fagerstrom: 'Baixa', peso: 70.9, obs: 'Quase abstinência.' }
];

/* 1.4 Chaves de armazenamento (LocalStorage) */
const CHAVES = {
  usuarios: 'tabagismo_usuarios',
  pacientes: 'tabagismo_pacientes',
  atendimentos: 'tabagismo_atendimentos',
  sessao: 'tabagismo_sessao'
};

/* ============================================================
   BLOCO 2 - FUNÇÕES DE PERSISTÊNCIA (LOCALSTORAGE)
   ============================================================ */

/* 2.1 Carrega um conjunto de dados (ou aplica o seed na 1ª vez) */
function carregarDados(chave, seed) {
  const bruto = localStorage.getItem(chave);
  if (bruto) {
    try { return JSON.parse(bruto); } catch (e) { /* dados corrompidos: recria */ }
  }
  localStorage.setItem(chave, JSON.stringify(seed));
  return JSON.parse(JSON.stringify(seed));
}

/* 2.2 Salva um conjunto de dados */
function salvarDados(chave, dados) {
  localStorage.setItem(chave, JSON.stringify(dados));
}

/* 2.3 Banco de dados em memória (espelho do LocalStorage) */
const db = {
  usuarios: carregarDados(CHAVES.usuarios, USUARIOS_INICIAIS),
  pacientes: carregarDados(CHAVES.pacientes, PACIENTES_INICIAIS),
  atendimentos: carregarDados(CHAVES.atendimentos, ATENDIMENTOS_INICIAIS),
  sessao: JSON.parse(localStorage.getItem(CHAVES.sessao) || 'null')
};

/* 2.4 Gera um novo id sequencial para uma coleção */
function proximoId(colecao) {
  return colecao.reduce((max, item) => Math.max(max, item.id), 0) + 1;
}

/* 2.5 Formata data ISO (YYYY-MM-DD) para dd/mm/aaaa */
function formatarData(iso) {
  if (!iso) return '—';
  const [ano, mes, dia] = iso.split('-');
  return `${dia}/${mes}/${ano}`;
}

/* 2.6 Formata data ISO para dd/mm/aaaa (mês por extenso) */
function formatarDataExtenso(iso) {
  if (!iso) return '—';
  const meses = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
  const [ano, mes, dia] = iso.split('-');
  return `${dia} ${meses[+mes - 1]} ${ano}`;
}

/* Fim bloco 1 - Dados de demonstração */
/* Fim bloco 2 - Funções de persistência */
