# AI Research Lab: Orquestração Multiagente com Google Cloud Scion

[![validate](https://github.com/IgorComune/AI-Research-Lab/actions/workflows/validate.yml/badge.svg)](https://github.com/IgorComune/AI-Research-Lab/actions/workflows/validate.yml)
![Scion](https://img.shields.io/badge/orchestration-Google%20Cloud%20Scion-4285F4)
![Harness](https://img.shields.io/badge/harness-Claude%20Code-D97757)
![Python](https://img.shields.io/badge/python-3.13-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)

> 🇺🇸 [Read in English](README.md)

Laboratório prático onde estudo **engenharia de IA agêntica**. Orquestro times de agentes
LLM autônomos com o [Google Cloud Scion](https://github.com/GoogleCloudPlatform/scion),
desenho papéis e skills de agentes e conduzo experimentos documentados sobre como sistemas
multiagente planejam, se comunicam, verificam o próprio trabalho e falham.

O principal entregável até agora é um **"time de tecnologia" generalista de agentes**. Você
entrega um objetivo de alto nível ao agente `tech-lead`, em Python, Rust, C++, C#, jogos ou
AI/ML. Ele monta um time do tamanho certo, seguindo papéis e práticas de TI, coordena o
trabalho e entrega um resultado verificado.

## Destaques

- 🤖 **Montagem autônoma de times:** o orquestrador classifica o objetivo, escolhe os papéis, escreve os briefs e inicia agentes em containers, sem passos manuais.
- 🧩 **10 templates de papéis + 5 skills reutilizáveis:** arquiteto, engenheiro de software, desenvolvedor de jogos, engenheiro de ML, QA, revisor de código, DevOps, pesquisador e redator técnico.
- ⚙️ **Operação testada de verdade:** ciclo de vida dos agentes (suspender, retomar, reencarnar), eventos agendados, aprovação humana, custo e observabilidade, e entrega via artifacts.
- 🔀 **Padrões de orquestração medidos:** pipeline, fan-out/fan-in (cerca de 1,8× mais rápido) e autor/revisor.
- 🔬 **Orientado a experimentos:** cada capacidade é testada em um experimento com hipóteses, linha do tempo, evidências e lições aprendidas.
- ✅ **Boas práticas:** validador de templates, testes, lint, CI no GitHub Actions e ADRs (registros de decisões de arquitetura).

## Temas praticados

`IA Generativa` · `Agentes LLM` · `Workflows agênticos` · `Orquestração multiagente` ·
`Padrão orquestrador–trabalhador` · `Engenharia de harness (Claude Code)` ·
`Engenharia de prompt e de contexto` · `Agent skills` · `Model Context Protocol (MCP)` ·
`Comunicação entre agentes (A2A)` · `Humano no circuito` · `Ciclo de vida de agentes` ·
`Agentes orientados a eventos` · `Observabilidade de LLMs (OpenTelemetry)` · `Controle de custos` · `Agentes em containers (Docker)` ·
`Google Cloud` · `Avaliação e verificação de saídas de agentes` · `Python` · `CI/CD`

## Como usar

```bash
python3 scripts/validate_templates.py          # valida templates e skills
bash scripts/sync-templates.sh                 # publica os templates no Hub do Scion
scion start meu-lead --type tech-lead --harness claude \
  "Read your objective at /workspace/objective.md and follow your role instructions."
```

## Experimentos

| # | Experimento | Resultado |
|---|---|---|
| [001](experiments/001-scion-baseline/report.md) | Baseline multiagente: um agente cria outro, eles trocam mensagens e arquivos | ✅ Todas as hipóteses principais confirmadas. O pesquisador terminou em cerca de 2 min |
| [002](experiments/002-tech-team-dryrun/README.md) | Time de TI: o `tech-lead` monta e coordena o próprio time | ✅ CLI entregue em cerca de 5 min, com 54 testes |
| [003](experiments/003-scion-operations/README.md) | Operação: ciclo de vida, eventos, humano no circuito, custo e entrega | ✅ Suspender mantém a memória e parar apaga. Alternativas documentadas para recursos desligados no hub |
| [004](experiments/004-orchestration-patterns/README.md) | Padrões de orquestração: pipeline, fan-out e autor/revisor | ✅ Fan-out cerca de 1,8× mais rápido. Inclui pesquisas sobre A2A e OpenTelemetry |

## Documentação

- [Arquitetura](docs/architecture.md)
- [Roadmap de aprendizado](docs/roadmap.md)
- [Notas de campo sobre o Scion](docs/scion-notes.md)
- [Decisões (ADRs)](docs/decisions/)
- [Experimentos](experiments/)

## Licença

[MIT](LICENSE) © Igor Comune
