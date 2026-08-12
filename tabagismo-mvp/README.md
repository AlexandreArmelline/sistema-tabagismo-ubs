# 🚭 Sistema Web para Registro e Análise de Indicadores no Grupo de Tabagismo — UBS Ipiranga

**PI UNIVESP · Turma 003 · Grupo DRP14 · Bacharelado em Tecnologia da Informação**

---

## 📌 Sobre o projeto

Este é o **MVP (Produto Mínimo Viável)** do sistema web — **apenas front-end** — desenvolvido para digitalizar e analisar os indicadores do grupo de tabagismo da UBS do Ipiranga (São Paulo/SP).

O objetivo é substituir o controle feito em planilhas informais por um sistema que:
- Cadastre e gerencie **pacientes**;
- Registre **atendimentos** com indicadores (cigarros/dia, fase do tratamento, dependência Fagerström, peso);
- Apresente um **dashboard** com gráficos de evolução e distribuição das fases;
- Gere **relatórios de indicadores** por período;
- Controle **usuários** da equipe (farmacêuticos, enfermeiros, médicos, etc.).

> ⚠️ **Atenção:** este é um MVP de front-end. Os dados são armazenados no **LocalStorage do navegador** (simulando o banco de dados). Em uma versão futura, será integrado a um backend real (API + banco de dados).

---

## 🚀 Como executar

### Opção 1 — Abrir direto no navegador (recomendado)
1. Abra a pasta `tabagismo-mvp/` no VS Code;
2. Clique com o botão direito em `index.html` → **"Open with Live Server"** (se tiver a extensão Live Server);
3. Ou simplesmente **dê dois cliques** no arquivo `index.html` para abrir no navegador.

### Opção 2 — Via terminal
```bash
cd tabagismo-mvp
# Se tiver Python:
python -m http.server 8000
# Depois acesse: http://localhost:8000
```

---

## 🔐 Credenciais de acesso (demo)

| Usuário | Senha | Perfil |
|---------|-------|--------|
| `admin@ubs.gov.br` | `admin123` | Administrador |
| `farmaceutica@ubs.gov.br` | `ubs123` | Farmacêutico |

---

## 🗂️ Estrutura de pastas

```
tabagismo-mvp/
├── index.html          → Estrutura das telas (login, dashboard, pacientes...)
├── css/
│   └── style.css       → Estilos (layout, cards, tabelas, responsividade)
├── js/
│   ├── dados.js        → Dados de demonstração + persistência (LocalStorage)
│   └── app.js          → Lógica do sistema (autenticação, CRUD, gráficos, relatórios)
└── assets/             → Pasta para futuras imagens/ícones
```

---

## 🧩 Funcionalidades

- 🔐 **Login / Logout** com sessão persistente
- 📊 **Dashboard** com KPIs (pacientes, atendimentos, taxa de abstinência, reuniões) e 2 gráficos (Chart.js)
- 👥 **CRUD de Pacientes** com busca por nome/CPF/RG
- 📝 **CRUD de Atendimentos** com filtro por fase do tratamento
- 🧑‍⚕️ **CRUD de Usuários** (equipe da UBS)
- 📄 **Relatórios de indicadores** por período (com opção de imprimir/salvar em PDF)
- 📱 **Responsivo** — funciona bem em tablets e celulares

---

## 🔮 Próximas etapas (fora do escopo deste MVP)

- [ ] Backend real (API REST) com banco de dados (ex.: Node.js + PostgreSQL)
- [ ] Controle de versão com Git/GitHub (versionamento do código)
- [ ] Autenticação segura (hash de senha, JWT)
- [ ] Gráfico individual de evolução por paciente
- [ ] Exportação de relatórios em Excel/PDF
- [ ] Testes de usabilidade com a farmacêutica e a comunidade

---

## 👥 Grupo

- Alexandre de Almeida Sakai
- Alexandre Armelline da Silva
- Lucas Oliveira de Assunção
- Alan Modesto da Silva
- Luis Henrique Bernardes Ramos

**Tutor/Facilitador:** Gustavo Zani

---

© 2026 · UNIVESP · Projeto Integrador — DRP14
