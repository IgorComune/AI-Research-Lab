# AI Research Lab: Orquestração Multiagente com Google Cloud Scion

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
- 🧩 **10 templates de papéis + 4 skills reutilizáveis:** arquiteto, engenheiro de software, desenvolvedor de jogos, engenheiro de ML, QA, revisor de código, DevOps, pesquisador e redator técnico.
- 🔬 **Orientado a experimentos:** cada capacidade é testada em um experimento com hipóteses, linha do tempo, evidências e lições aprendidas.
- ✅ **Boas práticas:** validador de templates, testes, lint, CI no GitHub Actions e ADRs (registros de decisões de arquitetura).

## Temas praticados

`IA Generativa` · `Agentes LLM` · `Workflows agênticos` · `Orquestração multiagente` ·
`Padrão orquestrador–trabalhador` · `Engenharia de harness (Claude Code)` ·
`Engenharia de prompt e de contexto` · `Agent skills` · `Model Context Protocol (MCP)` ·
`Comunicação entre agentes` · `Humano no circuito` · `Agentes em containers (Docker)` ·
`Google Cloud` · `Avaliação e verificação de saídas de agentes` · `Python` · `CI/CD`

## Como usar

```bash
python3 scripts/validate_templates.py          # valida templates e skills
bash scripts/sync-templates.sh                 # publica os templates no Hub do Scion
scion start meu-lead --type tech-lead --harness claude \
  "Read your objective at /workspace/objective.md and follow your role instructions."
```

## Documentação

- [Arquitetura](docs/architecture.md)
- [Roadmap de aprendizado](docs/roadmap.md)
- [Notas de campo sobre o Scion](docs/scion-notes.md)
- [Decisões (ADRs)](docs/decisions/)
- [Experimentos](experiments/)

## Licença

[MIT](LICENSE) © Igor Comune
