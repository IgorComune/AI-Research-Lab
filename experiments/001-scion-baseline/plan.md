# Experimento 001 — Scion Multi-Agent Baseline

- **Início:** 2026-12-15 21:32 UTC (18:32 em São Paulo)
- **Responsável:** agente `claude-first` (coordenador)
- **Harness:** somente `claude`

## Objetivo

Entender como diferentes agentes trabalham dentro do mesmo projeto Scion: delegação,
comunicação, uso de ferramentas, isolamento e custo.

## Hipóteses

1. **H1 — Criação autônoma:** um agente consegue criar outro agente (`scion start`)
   sem intervenção humana.
2. **H2 — Comunicação:** mensagens entre agentes (`scion message`) chegam completas e
   com baixa latência (menos de 1 min).
3. **H3 — Compartilhamento por arquivo:** com o workspace `shared-plain`, um arquivo escrito
   por um agente fica visível imediatamente para o outro.
4. **H4 — Ferramentas:** o agente pesquisador tem acesso a busca/fetch na web para
   investigar um tema técnico atual.
5. **H5 — Custo:** é possível medir, ao menos aproximadamente, o custo de um workflow
   com dois agentes.

## Papéis

| Agente | Papel | Escreve em |
|---|---|---|
| `claude-first` | Planejamento e consolidação | `plan.md`, `report.md` |
| `researcher-001` | Investigação independente | `findings-researcher.md` |

Regra de isolamento: cada agente escreve **apenas** nos próprios arquivos. Nenhum agente
faz commit; os commits são decididos pelo usuário.

## Tarefa de investigação

**Pergunta:** para os servidores MCP do AI-Research-Lab (experimento 003), devemos usar
**Python** ou **TypeScript**?

Critérios: maturidade do SDK oficial, ergonomia, transporte (stdio / Streamable HTTP),
testes e depuração (ex.: MCP Inspector), ecossistema de exemplos, encaixe com o
restante do lab (Python 3.13, `uv`), deploy (local e GCP).

O brief completo do pesquisador está em [`brief-researcher-001.md`](brief-researcher-001.md).

## Fluxo

1. `claude-first` escreve este plano e o brief.
2. `claude-first` cria `researcher-001` com `scion start --harness claude`.
3. `researcher-001` investiga e grava `findings-researcher.md`.
4. `researcher-001` avisa `claude-first` via `scion message` (testa H2) e conclui.
5. `claude-first` lê o arquivo (testa H3), valida e consolida em `report.md`.

## Avaliação

| Dimensão | Como medir |
|---|---|
| Comunicação | Timestamps de envio e recebimento; contexto completo ou não |
| Ferramentas | O que o pesquisador conseguiu usar, e o que falhou |
| Isolamento | Conflitos de escrita, arquivos inesperados, estado do git |
| Custo | Duração de cada agente; tokens se disponíveis (`scion usage` não está habilitado neste hub) |
| Qualidade | O resultado responde à pergunta com fontes verificáveis? |

## Registro de eventos

Preenchido durante a execução em `report.md`.
