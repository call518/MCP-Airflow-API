# Configuration and security

## Airflow connection

`AIRFLOW_API_BASE_URL` is the API root without the version suffix. The server
combines it with `AIRFLOW_API_VERSION`:

```dotenv
# Airflow 2.x
AIRFLOW_API_VERSION=v1
AIRFLOW_API_BASE_URL=http://localhost:8080/api

# Airflow 3.x
AIRFLOW_API_VERSION=v2
AIRFLOW_API_BASE_URL=http://localhost:8080/api
```

Set `AIRFLOW_API_USERNAME` and `AIRFLOW_API_PASSWORD` to an account with only
the permissions needed by the intended tool calls.

## Read-only mode

The server starts in read-only mode for Airflow API v1 and v2. To register
`trigger_dag`, `pause_dag`, `unpause_dag`, `create_connection`,
`update_connection`, and `delete_connection`, set the following on the MCP
server and restart it:

```dotenv
ALLOW_MODIFY_OPERATIONS=true
```

The server accepts `true` case-insensitively and ignores surrounding
whitespace. An unset, empty, or any other value keeps the tools unavailable,
including direct calls by name. Airflow still enforces the account's permissions.

- **Docker Compose** loads `.env` from the project directory. After editing
  it, run `docker compose up -d --force-recreate mcp-server` from that directory.
- **Local shell** can export the variable before running the MCP server or
  load the project `.env` with `uv run --env-file .env mcp-airflow-api`.
- **MCP clients that launch a stdio server** can set the variable in the
  server entry's `env` configuration. In the Claude Desktop MCPB extension,
  enable **Allow modification operations**. Restart the local server to apply
  the change.

With writes enabled and the required Airflow permissions, `unpause_dag`
can resume scheduling for a DAG. This example from an earlier version
shows `IS PAUSED` set to `False` for `example_complex`.

![The response shows IS PAUSED as False for example_complex](../img/screenshot-006.png)

## Transport

stdio is the default and is used by MCPB, `uvx`, and local MCP clients.

```bash
uv run mcp-airflow-api
```

For Streamable HTTP:

```bash
uv run mcp-airflow-api \
  --type streamable-http \
  --host 127.0.0.1 \
  --port 8000
```

The equivalent variables are `FASTMCP_TYPE`, `FASTMCP_HOST`, and
`FASTMCP_PORT`.

Streamable HTTP runs in stateless mode: the server issues no
`Mcp-Session-Id`, accepts each POST on its own, and ignores a session ID left
over from before a server restart. `GET` and `DELETE` on `/mcp` return 405.
Features that need a session are unavailable over HTTP: server-to-client
requests (sampling, elicitation, roots), standalone notifications such as
`list_changed`, and resuming a dropped stream. This server's tools use none of
them.

## Bearer authentication

Enable authentication before exposing Streamable HTTP outside localhost:

```dotenv
REMOTE_AUTH_ENABLE=true
REMOTE_SECRET_KEY=replace_with_a_strong_random_value
```

Clients must send:

```text
Authorization: Bearer <REMOTE_SECRET_KEY>
```

Bearer authentication does not provide encryption. Use HTTPS through a trusted
reverse proxy for remote access.

## Docker ports

Compose binds to localhost by default:

```dotenv
DOCKER_BIND_ADDRESS=127.0.0.1
DOCKER_EXTERNAL_PORT_OPENWEBUI=3002
DOCKER_EXTERNAL_PORT_MCP_SERVER=18002
DOCKER_EXTERNAL_PORT_MCPO_PROXY=8002
```

Changing `DOCKER_BIND_ADDRESS` to a non-loopback address exposes the service.
Do so only with an appropriate authentication, TLS, and firewall policy.

## Local files

Tracked files are templates. Put deployment-specific values in ignored local
files:

```bash
cp .env.example .env
cp mcp-config.json.http mcp-config.json.http.local
chmod 600 .env mcp-config.json.http.local
```

Compose mounts the MCPO local config read-only. Never put actual credentials in
README files, `.env.example`, tracked JSON, Dockerfiles, or workflows.

## Client URL examples

| Client location | MCP URL |
|---|---|
| Another Compose service | `http://mcp-server:8000/mcp` |
| Same host with default Compose ports | `http://localhost:18002/mcp` |
| Remote client | `https://your-server.example/mcp` |

The MCPO endpoint is separate from the MCP endpoint and is intended for OpenAPI
clients.
