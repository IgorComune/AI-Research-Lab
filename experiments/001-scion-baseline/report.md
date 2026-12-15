# Relatório — Experimento 001: Scion Multi-Agent Baseline

- **Data:** 2026-12-15 (horários em UTC; São Paulo = UTC−3)
- **Coordenador:** `claude-first` · **Pesquisador:** `researcher-001`
- **Harness:** `claude` em ambos (imagem `scion-claude:v0.4.0-preview.6`, template `default`)
- **Status:** concluído. Todas as hipóteses foram confirmadas, exceto H5, confirmada só em parte.

## Resumo

O workflow multiagente funcionou de ponta a ponta sem intervenção humana. O
coordenador criou o pesquisador, que investigou de forma independente, entregou um
arquivo e avisou por mensagem. O coordenador então verificou e consolidou o
resultado. O ciclo inteiro, da aprovação do usuário à consolidação, levou cerca de 4 minutos. O
pesquisador trabalhou por cerca de 2 minutos.

**Resposta à pergunta de teste:** os servidores MCP do lab devem ser escritos em **Python**,
com o SDK oficial `mcp` 2.x e o FastMCP 4.x quando houver necessidades de produção. TypeScript
fica como exceção, para edge, UI embutida ou bibliotecas que só existem em JS. Detalhes em
[`findings-researcher.md`](findings-researcher.md).

## Linha do tempo

| UTC | Evento |
|---|---|
| 21:32:04 | Usuário aprova o início do 001 |
| 21:32:12 | Coordenador confirma e escreve `plan.md` + brief |
| 21:32:40 | `scion start researcher-001 --harness claude` |
| 21:32:45 | Pesquisador pronto para receber input (cerca de 5 s) |
| 21:32:48 | Pesquisador começa |
| 21:34:38 | Pesquisador grava o arquivo e envia mensagem ao coordenador |
| 21:34:40 | Evento `COMPLETED` entregue ao coordenador |
| 21:34:52 | Coordenador inicia a verificação independente das fontes |

O pesquisador suspeitou que o relógio do container estivesse errado, porque achou 2 minutos
curto demais. O relógio está correto: o próprio harness registrou "Cooked for 2m 2s", e
os timestamps do hub batem com os do coordenador.

## Avaliação das hipóteses

| # | Hipótese | Resultado | Evidência |
|---|---|---|---|
| H1 | Um agente cria outro sem intervenção humana | ✅ Confirmada | `scion start` levou cerca de 5 s até o agente ficar pronto. Houve avisos de `.scion/` somente leitura (state.yaml), sem impacto |
| H2 | Mensagens entre agentes chegam completas e rápidas | ✅ Confirmada | A mensagem e o evento de estado chegaram em segundos, com o conteúdo íntegro. O hub criou automaticamente uma conversa direta entre os dois agentes |
| H3 | Arquivos compartilhados ficam visíveis de imediato | ✅ Confirmada | O `findings-researcher.md` ficou legível pelo coordenador assim que foi gravado (workspace `shared-plain`) |
| H4 | O pesquisador tem ferramentas de pesquisa na web | ✅ Confirmada | WebSearch, WebFetch e `curl` funcionaram, e ele rodou protótipos em Python e TS |
| H5 | O custo pode ser medido | ⚠️ Parcial | `scion usage` retorna 404 porque o registro de uso não está habilitado neste hub. Só a duração foi medida (cerca de 2 min do pesquisador) |

## Dimensões avaliadas

**Comunicação.** A mensagem com `@agente` mais o arquivo no workspace se mostrou um
padrão eficaz: a mensagem traz o resumo e o arquivo traz o conteúdo. Com isso, o
coordenador não depende de mensagens longas.

**Ferramentas.** O agente filho recebe as mesmas ferramentas do coordenador, incluindo
busca na web e um servidor MCP de artifacts. Por isso, o brief precisa limitar
explicitamente o que pode ser usado. O `uv` falta nos containers, e isso afeta os próximos
experimentos.

**Isolamento.**

- `/workspace` é **compartilhado**: as regras de "quem escreve o quê" no brief foram respeitadas e não houve conflito.
- `/tmp` é **privado** por container: os protótipos do pesquisador (`/tmp/mcp-proto-r001`) não são visíveis para o coordenador. Para compartilhar artefatos temporários, use `/scion-volumes/scratchpad`.
- `.scion/` é montado como somente leitura dentro dos agentes.
- Nenhum commit, branch ou alteração de git foi feito por nenhum dos agentes.

**Qualidade.** O coordenador conferiu as principais afirmações direto nos registros
de pacotes às 21:34:52, e todas bateram:

- `mcp` 2.3.0 (2026-10-02, Python ≥ 3.10)
- `fastmcp` 4.2.10 (2026-12-15), com 4.0.0 lançado em 2026-08-31
- `@modelcontextprotocol/server` 2.5.0 (2026-12-08); `sdk` 1.32.2; `inspector` 2.19.0
- Stars: python-sdk cerca de 25,2k; typescript-sdk cerca de 13,9k; servers cerca de 92,9k
- O README do Python SDK usa `MCPServer` e `mcp dev`

O pesquisador marcou com clareza as fontes não verificadas, como a doc do Cloud Run, e
resolveu sozinho uma contradição entre o buscador e o changelog.

**Custo.** Não foi possível medir em tokens. Ficam como pendência: habilitar o
registro de uso do hub (`tokenomics.usage_ledger`) ou estimar a partir do painel do provedor.

## Lições para os próximos experimentos

1. **Briefs em arquivo + mensagem curta de conclusão** funcionam bem. Vale manter o padrão.
2. **Tarefas pequenas terminam muito rápido.** Para medir o custo de coordenação, o próximo
   multiagente deve ter tarefas maiores ou paralelas, com mais de um pesquisador.
3. **Instalar `uv` na imagem** dos agentes (ou documentar `pip install uv` no brief).
4. **Habilitar o registro de uso** no hub antes de experimentos que comparam custo.
5. **Artefatos temporários vão para `/scion-volumes/scratchpad`**, não para `/tmp`.
6. Conferir fatos-chave do agente pesquisador continua sendo necessário, mas foi
   barato: cerca de 10 s com consultas diretas aos registros.

## Próximo passo sugerido

Experimento **003 — MCP Agent**, já com a decisão "Python + `mcp` 2.x" tomada: um servidor
MCP mínimo e um agente que o consome. O **002 — LLM comparison** pode rodar em paralelo,
com outro agente.

## Arquivos do experimento

- [`plan.md`](plan.md): plano e hipóteses
- [`brief-researcher-001.md`](brief-researcher-001.md): brief do pesquisador
- [`findings-researcher.md`](findings-researcher.md): entrega do pesquisador
- `report.md`: este relatório
