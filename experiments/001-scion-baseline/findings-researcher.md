# Findings — researcher-001 (Experimento 001)

**Pergunta:** os servidores MCP do AI-Research-Lab devem ser escritos em Python ou TypeScript?
**Data da pesquisa:** 2026-12-15 (dados de registro de pacotes consultados ao vivo nesta data).

## 1. Recomendação

**Use Python.** Construa os servidores com o SDK oficial `mcp` 2.x (classe `MCPServer`, a antiga FastMCP 1.0 incorporada ao SDK) e passe para o **FastMCP 4.x** (PrefectHQ, `fastmcp` no PyPI) quando precisar de recursos de produção, como provedores de auth, proxies/composição, OpenAPI→MCP e background tasks. Os dois SDKs oficiais são Tier 1, implementam a spec 2026-07-28 (que traz HTTP stateless) e rodam bem em stdio e Streamable HTTP. Por isso a linguagem não decide o lado técnico do MCP, e o que pesa é o encaixe com o resto do lab: agentes, código de avaliação, Python 3.13 e `uv` já estão em Python. Assim o servidor pode importar direto o código de pesquisa, ser testado com `pytest` por um cliente em memória e ir para o Cloud Run no mesmo container/toolchain. O servidor mínimo em Python também é o menor (~6 linhas, schema gerado dos type hints). Use TypeScript só como exceção: quando o servidor tiver de rodar em edge/Workers, embutir um front-end (MCP Apps/UI) ou reaproveitar uma biblioteca que só existe em JS.

## 2. Comparação

| Critério | Python | TypeScript | Vantagem |
|---|---|---|---|
| **Maturidade do SDK oficial** | `mcp` 2.0.0 estável em 2026-07-28 (mesmo dia da spec). Última versão 2.3.0 (2026-10-02). Linha 1.x mantida (1.30.0 em 2026-09-07). 21 releases no PyPI em 2026. Tier 1. | v2 dividido em `@modelcontextprotocol/server` / `client` / `core`. Última versão 2.5.0 (2026-12-08). 16 releases do `server` em 2026, mais 13 do v1 `@modelcontextprotocol/sdk` (1.32.2). Tier 1. Passa a suíte oficial de conformidade. | Empate; TS com cadência mais recente (Python sem release há ~2,5 meses) |
| **Frameworks de alto nível** | `MCPServer` (embutido no SDK) + **FastMCP 4.x** (4.0 GA em 2026-08-31, 4.2.10 em 2026-12-15, releases quase diárias; 3.4.x ainda mantido). Comunidade grande, auth corporativo, CLI. | `fastmcp` (punkpeye, npm 4.30.35), comunitário. Adapters oficiais para Express/Hono/Fastify/Workers. | **Python** (FastMCP é o framework mais completo do ecossistema) |
| **Ergonomia / código mínimo** | ~6 linhas: decorator `@mcp.tool()` + type hints + docstring geram o JSON Schema, e o SDK valida (Pydantic). | ~12 linhas: `registerTool` com schema explícito via Standard Schema (Zod/Valibot/ArkType) e conteúdo de retorno montado à mão. Tipagem estática forte e inferida do schema. | **Python** em concisão; TS em checagem estática |
| **Transportes** | stdio e Streamable HTTP (`mcp run server.py --transport streamable-http`, endpoint `/mcp`). HTTP stateless da spec 2026-07-28. Negocia versões antigas do protocolo. | stdio (`serveStdio`) e Streamable HTTP via adapters web-standard. Roda em Node ≥ 20, Bun e Deno. Stateless. | Empate (TS um pouco mais flexível em runtimes edge) |
| **Auth** | SDK: OAuth 2.1 (resource server) conforme a spec. FastMCP 4: provedores prontos, identity assertion, scope step-up, DCR, `AuthMiddleware`, proteção contra DNS rebinding em localhost (4.2.9). | SDK: suporte OAuth da spec, com issuer validation e credential binding na v2. Mais "faça você mesmo" via middleware do framework HTTP. | **Python** (via FastMCP) |
| **Testes e depuração** | MCP Inspector via `mcp dev server.py` (atalho do `mcp[cli]`). `Client(server)` em memória, sem subprocesso, que testei: `pytest` direto. FastMCP também tem cliente em memória. | MCP Inspector (`npx @modelcontextprotocol/inspector`, latest 2.19.0; o próprio Inspector é TS). Testes com Vitest/Jest + client do SDK e transporte em memória. | Leve vantagem **Python** (cliente em memória trivial + pytest, que o lab já usa) |
| **Ecossistema** | Repo `python-sdk`: ~25,2k stars. PyPI `mcp`: ~377M downloads/mês. FastMCP muito difundido. | Repo `typescript-sdk`: ~13,9k stars. npm `@modelcontextprotocol/sdk` ~404M + `server` ~156M downloads/mês. Muitos servidores de referência (repo `servers`, ~92,9k stars) e o Inspector estão em TS. | **TS** em volume de servidores/exemplos; Python próximo |
| **Encaixe com o lab** | Mesma linguagem dos agentes e das avaliações (Python 3.13 + `uv`). Pode importar módulos do lab sem fronteira de processo/linguagem. Um único lockfile/toolchain. | Exige segundo toolchain (Node 24/npm), duplicação de modelos de dados e fronteira entre linguagens. | **Python** (decisivo) |
| **Deploy local** | `uv run` / `uvx`. Clientes (Claude Code, etc.) chamam via stdio. | `npx` / `node`. Igualmente simples. | Empate |
| **Deploy Google Cloud** | Cloud Run aceita Python (source deploy ou container). Doc oficial cobre Streamable HTTP + IAM/OIDC. Stateless facilita autoscaling. | Mesmo suporte (Node é o outro exemplo citado na doc). Opção extra: Workers/edge. | Empate |

Protótipos (descartáveis, em `/tmp/mcp-proto-r001`): os servidores mínimos das duas linguagens funcionaram na primeira tentativa (detalhes na seção 5).

## 3. Fontes

Acessadas em 2026-12-15. [V] = verifiquei o conteúdo nesta sessão (fetch ou API). [B] = só snippet/resumo do buscador, não verificado.

- [V] Blog MCP — SDK betas para a spec 2026-07-28: https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/
- [V] README do Python SDK (exemplo `MCPServer`, `mcp dev`, streamable-http): https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md
- [V] Docs do TypeScript SDK v2 (exemplo mínimo, adapters, runtimes): https://ts.sdk.modelcontextprotocol.io/v2/index.md
- [V] PyPI JSON API `mcp` (versões/datas): https://pypi.org/pypi/mcp/json
- [V] PyPI JSON API `fastmcp`: https://pypi.org/pypi/fastmcp/json
- [V] npm registry: https://registry.npmjs.org/@modelcontextprotocol/server, https://registry.npmjs.org/@modelcontextprotocol/sdk, https://registry.npmjs.org/@modelcontextprotocol/inspector, https://registry.npmjs.org/fastmcp
- [V] GitHub API (stars/forks/último push): https://api.github.com/repos/modelcontextprotocol/python-sdk, .../typescript-sdk, .../servers
- [V] Downloads: https://pypistats.org/api/packages/mcp/recent e https://api.npmjs.org/downloads/point/last-month/@modelcontextprotocol/sdk (e `/server`)
- [V] FastMCP changelog/updates (4.0–4.2.10): https://gofastmcp.com/updates.md
- [B] Cloud Run — Host MCP servers (Streamable HTTP sim, stdio não; auth IAM/OIDC/proxy): https://docs.cloud.google.com/run/docs/host-mcp-servers
- [B] Guia de migração TS v1→v2: https://ts.sdk.modelcontextprotocol.io/v2/migration/upgrade-to-v2
- [B] FastMCP 3.0 (lançado em 2026-01-21): https://gofastmcp.com/docs/v3/updates.md
- [B] Pydantic — artigo sobre o Python SDK v2 beta: https://pydantic.dev/articles/mcp-python-sdk-v2-beta.md

## 4. Riscos e incertezas

- **Cadência do SDK Python:** a última versão do `mcp` é 2.3.0, de 2026-10-02, enquanto o TS lançou 2.5.0 em 2026-12-08. Pode ser só estabilidade, mas convém acompanhar; o FastMCP compensa com releases muito frequentes.
- **Dois "FastMCPs" em Python:** o `MCPServer` do SDK oficial (ex-FastMCP 1.0) e o pacote `fastmcp` 4.x (PrefectHQ) têm APIs parecidas, mas não idênticas. Escolha um por servidor e fixe as versões no `uv.lock`. O FastMCP lança quase todo dia, inclusive correções de segurança que "apertam" entradas antes aceitas, então pode haver quebras sutis.
- **Breaking changes da v2:** muitos exemplos da internet ainda usam a API 1.x (`from mcp.server.fastmcp import FastMCP`, `@modelcontextprotocol/sdk`). Para não seguir tutoriais desatualizados, use a documentação v2.
- **Requisitos de Python:** `mcp` exige ≥ 3.10 e `fastmcp` ≥ 3.11. O 3.13 do lab é compatível. Os números de downloads e stars são aproximados e incluem tráfego de CI e dependências transitivas.
- **Fonte do Cloud Run não verificada por fetch:** baseei-me no snippet do buscador. O conteúdo condiz com o que eu já sabia (só Streamable HTTP, sem stdio), mas confirme antes do experimento 003.
- **Inspector é TS:** mesmo com servidores em Python, a depuração usa Node/npx. Isso não é problema, porque Node 24 está disponível.
- O resumo do buscador que dizia "FastMCP 4 estável em 2026-09-15" contradiz o changelog oficial, que dá 4.0.0 GA em 2026-08-31. Usei o changelog.

## 5. Relato de ambiente

- **Início:** 2026-12-15T21:32:48Z. **Fim:** 2026-12-15T21:33:48Z, segundo `date -u` logo antes de escrever este arquivo. ⚠️ O intervalo de cerca de 1 min parece curto demais para todas as chamadas de rede feitas. O relógio do container pode estar estranho, então compare com os timestamps da mensagem recebida pelo coordenador.
- **Workspace:** `/workspace`, `SCION_WORKSPACE_MODE=shared-plain`, `SCION_WORKSPACE_GIT=true`, `SCION_GIT_DEPTH` não definido. `git status` mostrava só `.scion/` e `experiments/` não rastreados. Não fiz nenhuma operação git de escrita.
- **Ferramentas disponíveis e usadas:**
  - **WebSearch: funcionou.** Teve de ser carregada via ToolSearch (ferramenta "deferred"). Os resumos do buscador às vezes trazem afirmações imprecisas, como a data do FastMCP 4.
  - **WebFetch: funcionou** (blog MCP, README Python, docs TS, changelog FastMCP). Ele responde por meio de um modelo pequeno que resume, não com o texto bruto.
  - **Shell + `curl`: funcionou.** Acesso direto à internet do container, sem proxy aparente: PyPI JSON API, npm registry, GitHub API sem token, pypistats, npm downloads. Foi a fonte mais confiável para versões e datas.
  - **Protótipos em `/tmp/mcp-proto-r001`:**
    - Python 3.13.5: `python3 -m venv` + `pip install mcp==2.3.0`. Com `MCPServer` e um tool `add` testado via `Client(server)` em memória, `list_tools` e `call_tool` funcionaram (`{'result': 3}`), e uma entrada inválida voltou com `is_error=True`. Tempo de execução de ~0,6 s.
    - TypeScript: `npm i` local de `@modelcontextprotocol/server@2.5.0` + `zod` (engine `node >=20`). O servidor stdio respondeu a `initialize` e `tools/call` enviados por pipe (`"text":"3"`).
    - Nenhum pacote global foi instalado.
- **O que falhou / surpresas:**
  - **`uv` não está instalado no container**, apesar de ser a ferramenta oficial do lab. Usei `venv` + `pip`.
  - Existe um servidor MCP de "artifacts" conectado à sessão, que não usei porque o brief pede só o arquivo local.
  - O workspace é `shared-plain`, portanto o arquivo aparece imediatamente para o coordenador (H3). Escrevi apenas `findings-researcher.md` dentro de `/workspace`.
  - Não criei outros agentes.
  - A mensagem ao coordenador será enviada via `scion message` logo após gravar este arquivo.
