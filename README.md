# MCP-Airflow-API

> Use Claude, OpenWebUI, and other MCP clients to inspect and operate Apache
> Airflow through its REST API.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/mcp-airflow-api)](https://pypi.org/project/mcp-airflow-api/)
[![Docker Pulls](https://img.shields.io/docker/pulls/call518/mcp-server-airflow-api)](https://hub.docker.com/r/call518/mcp-server-airflow-api)
[![Release workflow](https://github.com/call518/MCP-Airflow-API/actions/workflows/pypi-publish.yml/badge.svg)](https://github.com/call518/MCP-Airflow-API/actions/workflows/pypi-publish.yml)

## What is MCP-Airflow-API?

MCP-Airflow-API turns plain-language requests into Apache Airflow REST API
calls. One server supports Airflow 2.x API v1 and Airflow 3.x API v2, selected
with `AIRFLOW_API_VERSION`.

- Inspect DAGs, DAG runs, task instances, pools, variables, connections, and
  cluster health.
- Start in read-only mode. Opt in to triggering, pausing, and unpausing DAGs
  and managing connections with `ALLOW_MODIFY_OPERATIONS=true`.
- Use local stdio or Streamable HTTP transport.
- Run with Claude Desktop, OpenWebUI, any MCP client, or the optional MCPO
  OpenAPI compatibility proxy.

Example requests:

```text
Show the currently running DAGs.
List failed task instances from the last 24 hours.
Trigger the example_etl DAG.  # Requires ALLOW_MODIFY_OPERATIONS=true
Show assets updated by data_ingestion.  # Airflow 3.x only
```

**More requests to try:** see
[Example queries by area](docs/usage-guide.md#example-queries-by-area) for
DAGs, task instances, XComs, pools, variables, configuration, monitoring,
assets, datasets, users, plugins, and providers.

## Quick Start

![An MCP client connects to a model provider and reaches Airflow through the MCP server, optionally via MCPO](img/MCP-Workflow-of-Quickstart-Tutorial.png)

The target service in the diagram is the Airflow REST API. This server
supports stdio (Claude Desktop and Claude Code CLI) and Streamable HTTP
(OpenWebUI).

Choose one path. Each requires an Airflow account and network access to its API.
For a test cluster, see
[Airflow-Docker-Compose](https://github.com/call518/Airflow-Docker-Compose).

<a id="claude-desktop-integration"></a>

### Option A: Claude Desktop with MCPB

1. Download `mcp-airflow-api-<version>.mcpb` from the latest
   [GitHub Release](https://github.com/call518/MCP-Airflow-API/releases/latest).
2. In Claude Desktop, open **Settings → Extensions → Advanced settings →
   Install Extension…** and select the bundle.
3. Choose API `v1` for Airflow 2.x or `v2` for Airflow 3.x, then enter the API
   base URL, user name, and password.
4. Ask: `Show the health of my Airflow cluster.`

The base URL excludes the version suffix, for example
`http://localhost:8080/api`. See the
[Claude Desktop guide](docs/claude-desktop-guide.md) for `uvx`, source, and
remote alternatives.

### Option B: OpenWebUI with Docker Compose

Requirements: Git, Docker with the Compose plugin, and a model provider for
OpenWebUI whose model supports tool calling.

**1. Configure**

```bash
git clone https://github.com/call518/MCP-Airflow-API.git
cd MCP-Airflow-API
cp .env.example .env
cp mcp-config.json.http mcp-config.json.http.local
chmod 600 mcp-config.json.http.local
openssl rand -hex 32   # use the output as WEBUI_SECRET_KEY
vi .env                # set WEBUI_SECRET_KEY and the AIRFLOW_* values
```

**2. Start**

```bash
docker compose up -d
docker compose ps      # wait until mcp-server is healthy
```

The default stack exposes only localhost:

- OpenWebUI: `http://localhost:3002`
- MCP server: `http://localhost:18002/mcp`
- Optional MCPO/OpenAPI proxy: `http://localhost:8002`

**3. Connect a model provider**

These steps apply to both the direct MCP connection and MCPO.

1. Open `http://localhost:3002` and create the administrator account.
2. Under **Settings → Admin → Connections**, add an OpenAI connection with URL
   `https://api.openai.com/v1`, **Auth** `Bearer` with your OpenAI API key, and
   **API Type** set to **Chat Completions**, then save it. For another provider,
   see the [OpenWebUI guide](docs/openwebui-guide.md#connect-a-model-provider).
3. The Quick Start calls tools through Chat Completions with model reasoning
   turned off, using this default already present in `.env.example`:

   ```dotenv
   DEFAULT_MODEL_PARAMS={"reasoning_effort":"none"}
   ```

   This value requires **API Type: Chat Completions**. With **Responses**,
   OpenWebUI still sends `reasoning_effort`, and every request fails with
   `Unsupported parameter: 'reasoning_effort'`. If the `open-webui-data` volume
   already exists, set the same value under **Settings → Admin → Models → Model
   Defaults → Model Parameters** because its saved database value takes
   precedence. To keep model reasoning through **Responses** instead, see the
   [OpenWebUI guide](docs/openwebui-guide.md#openai-api-type-and-reasoning-models).

**4. Connect the MCP server**

1. Under **Settings → Admin → Tools → Integrations → External Tool Servers**,
   add a connection of type **MCP (Streamable HTTP)** with the internal Docker
   URL `http://mcp-server:8000/mcp` and authentication `None`. Do not use the
   host URL from inside the Docker network.
2. In a new chat, enable the connection under **Integrations → Tools** and ask:
   `Use mcp-airflow-api to show the Airflow cluster health.`

> **MCPO is optional.** OpenWebUI connects directly to MCP; MCPO exists for
> OpenAPI clients. Start without it using
> `docker compose up -d mcp-server open-webui`.

See the [OpenWebUI guide](docs/openwebui-guide.md) for MCPO setup,
authentication, OpenAI reasoning models, and troubleshooting.

### Claude Code CLI with uvx

With Claude Code (`claude`) and uv (`uvx`) installed, run this command from the
project directory where you use Claude Code. The `local` scope registers the
server for your account in that project only. Replace the API base URL and user
name with your own values. Use `v1` for Airflow 2.x or `v2` for Airflow 3.x, and
leave `/v1` or `/v2` off the base URL.

```bash
claude mcp add \
  --env AIRFLOW_API_VERSION=v1 \
  --env AIRFLOW_API_BASE_URL=http://localhost:8080/api \
  --env AIRFLOW_API_USERNAME=your-airflow-user \
  --env 'AIRFLOW_API_PASSWORD=${AIRFLOW_API_PASSWORD}' \
  --scope local --transport stdio mcp-airflow-api \
  -- uvx --python 3.12 mcp-airflow-api --type stdio
```

Start Claude Code from the same directory with `AIRFLOW_API_PASSWORD` in its
environment. For example, this Bash snippet prompts for it without echoing it
or saving the password in the MCP configuration.

```bash
IFS= read -rs -p 'Airflow API password: ' AIRFLOW_API_PASSWORD
printf '\n'
AIRFLOW_API_PASSWORD="$AIRFLOW_API_PASSWORD" claude
```

In Claude Code, run `/mcp` to check that `mcp-airflow-api` is connected, then
ask `List the first 5 DAGs in my Airflow cluster.`

See the [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)
for registration scopes and connection status.

### Other installation methods

| Method | Command or guide |
|---|---|
| PyPI with `uvx` | `uvx --python 3.12 mcp-airflow-api` |
| Claude Desktop JSON configuration | [Claude Desktop guide](docs/claude-desktop-guide.md) |
| Local development | `uv sync --frozen && uv run mcp-airflow-api` |
| Streamable HTTP | `uv run mcp-airflow-api --type streamable-http` |
| OpenWebUI and MCPO | [OpenWebUI guide](docs/openwebui-guide.md) |

## Configuration

| Variable | Required | Description |
|---|---:|---|
| `AIRFLOW_API_VERSION` | No | `v1` for Airflow 2.x (default), `v2` for Airflow 3.x |
| `AIRFLOW_API_BASE_URL` | Yes | API root without `/v1` or `/v2`, such as `http://localhost:8080/api` |
| `AIRFLOW_API_USERNAME` | Yes | Airflow API user name |
| `AIRFLOW_API_PASSWORD` | Yes | Airflow API password |
| `ALLOW_MODIFY_OPERATIONS` | No | Set to `true` to enable tools that change Airflow state. Defaults to `false`. |
| `MCP_LOG_LEVEL` | No | `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `CRITICAL` |
| `FASTMCP_TYPE` | No | `stdio` (default) or `streamable-http` |
| `FASTMCP_HOST` | HTTP only | Bind address; defaults to `127.0.0.1` |
| `FASTMCP_PORT` | HTTP only | Listen port; defaults to `8000` |
| `REMOTE_AUTH_ENABLE` | HTTP only | Enable Bearer authentication |
| `REMOTE_SECRET_KEY` | When auth enabled | Bearer token shared with MCP clients |

See [Configuration and security](docs/configuration.md) for Docker port
settings, authentication, and client examples.

## Safety and security

- State-changing tools require `ALLOW_MODIFY_OPERATIONS=true` at server startup
  and the corresponding permissions on the configured Airflow account.
  Review tool calls and use a least-privilege Airflow account.
- Keep `.env` and `mcp-config.json.*.local` files out of Git. Tracked examples
  contain placeholders only.
- Compose binds HTTP ports to `127.0.0.1` by default. Before exposing the MCP
  server remotely, enable Bearer authentication and put it behind HTTPS.
- MCPB runs locally over stdio and does not use the HTTP Bearer settings.

## Compatibility

- Python 3.12 or newer
- Airflow 2.x through REST API v1
- Airflow 3.x through REST API v2; asset tools are v2-only
- Claude Desktop MCPB, generic stdio/Streamable HTTP MCP clients, OpenWebUI,
  and optional MCPO/OpenAPI clients

Exact endpoint availability still depends on the Airflow version and the
configured account's permissions.

## Documentation

| Guide | Contents |
|---|---|
| [Claude Desktop](docs/claude-desktop-guide.md) | MCPB, `uvx`, source, and remote connections |
| [OpenWebUI](docs/openwebui-guide.md) | Model provider, direct MCP, optional MCPO, OpenAI API type and reasoning models, troubleshooting |
| [Configuration and security](docs/configuration.md) | Environment variables, ports, Bearer authentication |
| [Usage guide](docs/usage-guide.md) | [Example queries by area](docs/usage-guide.md#example-queries-by-area) |
| [API coverage](api_coverage_analysis.md) | Detailed tool and Airflow endpoint coverage |

## Development

```bash
uv sync --frozen
uv run pytest -ra
```

Run locally over stdio:

```bash
AIRFLOW_API_VERSION=v1 \
AIRFLOW_API_BASE_URL=http://localhost:8080/api \
AIRFLOW_API_USERNAME=airflow \
AIRFLOW_API_PASSWORD=airflow \
uv run mcp-airflow-api
```

Build an MCPB without including local configuration or credentials:

```bash
scripts/build-mcpb.sh 0.0.0 /tmp/mcp-airflow-api-mcpb-check
unzip -l /tmp/mcp-airflow-api-mcpb-check/mcp-airflow-api-0.0.0.mcpb
```

### Publishing a release

From the release commit, replace `X.Y.Z` with the release version and push the
annotated tag to GitHub.

```bash
git tag -a X.Y.Z -m X.Y.Z && git push origin X.Y.Z
```

The tag workflow generates `CHANGELOG.md` from Git history before publishing
packages and attaches it alongside the Claude Desktop bundle in the GitHub
Release. The generated changelog is ignored by Git.

## License

[MIT](LICENSE)
