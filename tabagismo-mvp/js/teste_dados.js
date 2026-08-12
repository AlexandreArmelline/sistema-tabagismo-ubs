/* ============================================================
   BLOCO 1 - SCRIPT DE TESTE DOS DADOS (executar com Node.js)
   ============================================================
   1.1 Simula o localStorage (inexistente no Node.js)
   1.2 Carrega o arquivo dados.js
   1.3 Valida a integridade dos dados
   ============================================================ */

/* 1.1 Simulação do localStorage */
globalThis.localStorage = {
  _dados: {},
  getItem(chave) { return Object.prototype.hasOwnProperty.call(this._dados, chave) ? this._dados[chave] : null; },
  setItem(chave, valor) { this._dados[chave] = String(valor); },
  removeItem(chave) { delete this._dados[chave]; }
};

/* 1.2 Carrega o dados.js */
const fs = require('fs');
let codigo = fs.readFileSync(__dirname + '/dados.js', 'utf8');
// Converte as declarações 'const' principais em globais (eval não expõe const)
codigo = codigo
  .replace('const USUARIOS_INICIAIS', 'globalThis.USUARIOS_INICIAIS')
  .replace('const PACIENTES_INICIAIS', 'globalThis.PACIENTES_INICIAIS')
  .replace('const ATENDIMENTOS_INICIAIS', 'globalThis.ATENDIMENTOS_INICIAIS')
  .replace('const CHAVES', 'globalThis.CHAVES')
  .replace('const db', 'globalThis.db');
eval(codigo);

/* 1.3 Validações */
console.log('=== TESTE DOS DADOS (dados.js) ===\n');

console.log('Usuários iniciais.........:', USUARIOS_INICIAIS.length);
console.log('Pacientes iniciais........:', PACIENTES_INICIAIS.length);
console.log('Atendimentos iniciais.....:', ATENDIMENTOS_INICIAIS.length);
console.log('Banco em memória..........:', Object.keys(db).join(', '));

// 1.3.1 Atendimentos sem paciente (órfãos)
const idsPac = new Set(PACIENTES_INICIAIS.map(p => p.id));
const orfaos = ATENDIMENTOS_INICIAIS.filter(a => !idsPac.has(a.pacienteId));
console.log('Atendimentos órfãos........:', orfaos.length);

// 1.3.2 Fases utilizadas
console.log('Fases utilizadas...........:', [...new Set(ATENDIMENTOS_INICIAIS.map(a => a.fase))].join(' | '));

// 1.3.3 Fases inválidas (devem conter o padrão "N - Nome")
const fasesValidas = /^\d - /;
const fasesInvalidas = ATENDIMENTOS_INICIAIS.filter(a => !fasesValidas.test(a.fase));
console.log('Fases fora do padrão........:', fasesInvalidas.length);

// 1.3.4 Cigarros/dia negativos ou não numéricos
const cigarrosInvalidos = ATENDIMENTOS_INICIAIS.filter(a => isNaN(a.cigarrosDia) || a.cigarrosDia < 0);
console.log('Atend. c/ cigarros inválidos:', cigarrosInvalidos.length);

// 1.3.5 Valores de Fagerström
const fagerstromValidos = ['Muito baixa', 'Baixa', 'Moderada', 'Alta', 'Muito alta'];
const fagerstromInvalidos = ATENDIMENTOS_INICIAIS.filter(a => !fagerstromValidos.includes(a.fagerstrom));
console.log('Fagerström inválidos........:', fagerstromInvalidos.length);

// 1.3.6 Pacientes duplicados por CPF
const cpfs = PACIENTES_INICIAIS.map(p => p.cpf);
const cpfsDuplicados = cpfs.filter((c, i) => cpfs.indexOf(c) !== i);
console.log('CPFs duplicados............:', cpfsDuplicados.length);

// 1.3.7 Resumo por paciente
console.log('\n--- Atendimentos por paciente ---');
PACIENTES_INICIAIS.forEach(p => {
  const atts = ATENDIMENTOS_INICIAIS.filter(a => a.pacienteId === p.id).length;
  console.log(`  Paciente ${p.id} (${p.nome}): ${atts} atendimentos`);
});

// 1.3.8 Testa persistência (salvar e recarregar)
const antes = db.pacientes.length;
localStorage.setItem(CHAVES.pacientes, JSON.stringify(db.pacientes));
const bruto = localStorage.getItem(CHAVES.pacientes);
const recarregado = JSON.parse(bruto).length;
console.log('\n--- Teste de persistência ---');
console.log('Pacientes salvos..........:', antes);
console.log('Pacientes recarregados....:', recarregado);
console.log('Persistência OK?...........:', antes === recarregado ? 'SIM' : 'NÃO');

console.log('\n=== FIM DO TESTE (todos os checks executados) ===');
