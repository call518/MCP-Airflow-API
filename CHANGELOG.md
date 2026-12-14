# Changelog

Generated from Git history by `python scripts/generate_changelog.py`.
Each release lists its non-merge commits, newest first, except commits
that change only CHANGELOG.md; dates are tag dates in UTC.

## [3.8.6](https://github.com/call518/MCP-Airflow-API/compare/3.8.5...3.8.6) - 2026-12-14

- feat: default to read-only mode and make Airflow writes opt-in ([cb9fb46](https://github.com/call518/MCP-Airflow-API/commit/cb9fb462eb13c05f847cf3a7b52081384f16bf2c))
- Fix LICENSE ([df8a0ca](https://github.com/call518/MCP-Airflow-API/commit/df8a0ca6ae5d4f25b7e643562758b977d6cd45d5))

## [3.8.5](https://github.com/call518/MCP-Airflow-API/compare/3.8.4...3.8.5) - 2026-12-11

- chore(release): add CHANGELOG.md generated from release tags ([85ff0ad](https://github.com/call518/MCP-Airflow-API/commit/85ff0adf397b0c70e5c94e20490b72a3a219028c))
- chore(release): list commits newest first with UTC author dates ([cbb6651](https://github.com/call518/MCP-Airflow-API/commit/cbb66511952d7da1a1319950e62e7253c9afc0eb))
- ci(deps): bump astral-sh/setup-uv from 10.4.0 to 10.4.2 ([5c55301](https://github.com/call518/MCP-Airflow-API/commit/5c55301a328975437069e395d48bd753a60d7e4d))
- build(deps): bump filelock from 4.2.1 to 4.3.0 ([2bfc445](https://github.com/call518/MCP-Airflow-API/commit/2bfc445197fed1ce704dfe6ea1a2ebf7d570a564))

## [3.8.4](https://github.com/call518/MCP-Airflow-API/compare/3.8.3...3.8.4) - 2026-12-05

- fix: run Streamable HTTP transport in stateless mode ([4f2e5ab](https://github.com/call518/MCP-Airflow-API/commit/4f2e5ab99e1ff112a59dd78402246dc767ff0a50))
- docker(deps): bump rockylinux from 9.3 to 10.3 ([086dff9](https://github.com/call518/MCP-Airflow-API/commit/086dff994192e8c95d1704b56331d03a4f20f59a))
- ci(deps): bump astral-sh/setup-uv from 10.3.3 to 10.4.0 ([b615897](https://github.com/call518/MCP-Airflow-API/commit/b615897ff566be85d3b3e13d8711371f8a067f9a))
- ci(deps): bump dnspython from 2.9.0 to 2.9.2 ([007783f](https://github.com/call518/MCP-Airflow-API/commit/007783ff7f8546394aa6025e9d79e530cef39dae))
- ci(deps): bump opentelemetry-api from 1.45.1 to 1.45.2 ([178f072](https://github.com/call518/MCP-Airflow-API/commit/178f072bf5a365e338f18744469e2506d3d8f9ae))

## [3.8.3](https://github.com/call518/MCP-Airflow-API/compare/3.8.2...3.8.3) - 2026-11-13

- feat(mcpb): add bundle icon and rename display name ([cc77eff](https://github.com/call518/MCP-Airflow-API/commit/cc77effc27b58c6ee55e0a19c5cbdef79710c66b))
- Update AGENTS.md ([c4547c7](https://github.com/call518/MCP-Airflow-API/commit/c4547c7a8e1eb0c47c2c980c2086dc2162c0c2a1))

## [3.8.2](https://github.com/call518/MCP-Airflow-API/compare/3.8.1...3.8.2) - 2026-11-12

- refactor!: replace prompt template with MCP server instructions ([8615360](https://github.com/call518/MCP-Airflow-API/commit/8615360289dab52541631783eaf1c0ee38de5f95))

## [3.8.1](https://github.com/call518/MCP-Airflow-API/compare/3.8.0...3.8.1) - 2026-11-11

- fix: read Airflow API v1/v2 response fields by their real names ([ead01c9](https://github.com/call518/MCP-Airflow-API/commit/ead01c95931a2e2985ffeab188834696333a0953))
- fix: send logical\_date when triggering DAG runs on Airflow 3.x ([ab3ef1b](https://github.com/call518/MCP-Airflow-API/commit/ab3ef1bd8da67fcca6ba62702df12bfe56a6cd4a))
- Update .env.example ([518d05e](https://github.com/call518/MCP-Airflow-API/commit/518d05e7d7ade880dae3c038037db950487ccad7))

## [3.8.0](https://github.com/call518/MCP-Airflow-API/compare/3.7.9...3.8.0) - 2026-11-11

- docs: document OpenAI connection and API Type for OpenWebUI quick start ([9ff50d5](https://github.com/call518/MCP-Airflow-API/commit/9ff50d597a6f0183c5c1c9c56c6ffda51dd432a3))

## [3.7.9](https://github.com/call518/MCP-Airflow-API/compare/3.7.8...3.7.9) - 2026-11-11

- fix(mcpb): show env variable names in user config titles ([837339d](https://github.com/call518/MCP-Airflow-API/commit/837339dc23fcf3472bfeb8408340af8e82273f3a))

## [3.7.8](https://github.com/call518/MCP-Airflow-API/compare/3.7.7...3.7.8) - 2026-11-11

- fix: pin MCPB runtime to Python 3.12 ([0e539b3](https://github.com/call518/MCP-Airflow-API/commit/0e539b3a1662c27a8323dd2929745ae5d5e60494))
- Update docker-compose.yml ([2b41fd3](https://github.com/call518/MCP-Airflow-API/commit/2b41fd33822788c6da6731a332b3f2dceb0a345f))
- Update docker-compose.yml ([fea7488](https://github.com/call518/MCP-Airflow-API/commit/fea7488b4cba0c99102c172066fc3e0d88a9e15f))

## [3.7.7](https://github.com/call518/MCP-Airflow-API/compare/3.7.6...3.7.7) - 2026-11-11

- feat: add MCPB packaging and refresh deployment guides ([01b4aff](https://github.com/call518/MCP-Airflow-API/commit/01b4aff771b15f015eaaef8169b36a8a5823290c))
- ci(deps): bump astral-sh/setup-uv from 10.3.2 to 10.3.3 ([1bc37a7](https://github.com/call518/MCP-Airflow-API/commit/1bc37a7d0e17d0c494c68c364fc9ad894a373e21))

## [3.7.6](https://github.com/call518/MCP-Airflow-API/compare/3.7.5...3.7.6) - 2026-10-31

- fix: correct task instance listing routes and filters ([83888f3](https://github.com/call518/MCP-Airflow-API/commit/83888f34f5aad7c57cdb3460f6f4b65b2f811add))

## [3.7.5](https://github.com/call518/MCP-Airflow-API/compare/3.7.4...3.7.5) - 2026-10-28

- ci(deps): bump authlib from 1.6.12 to 1.9.1 ([87985c9](https://github.com/call518/MCP-Airflow-API/commit/87985c99d3b06b62acd977c7b2ef9693c9800f5e))
- ci(deps): bump dnspython from 2.8.0 to 2.9.0 ([f226119](https://github.com/call518/MCP-Airflow-API/commit/f226119ef8062795a666a4bdbeeccd17484fea02))
- ci(deps): bump astral-sh/setup-uv from 9.0.0 to 10.3.2 ([63cda85](https://github.com/call518/MCP-Airflow-API/commit/63cda85bd5ecce9fdf998a858a119358f296c55e))

## [3.7.4](https://github.com/call518/MCP-Airflow-API/compare/3.7.3...3.7.4) - 2026-10-25

- fix(tests): validate MCP parameter descriptions in input schema ([93f1f11](https://github.com/call518/MCP-Airflow-API/commit/93f1f11f0212d4a274ef99ea12b14a3d302a5c27))

## [3.7.3](https://github.com/call518/MCP-Airflow-API/compare/3.7.2...3.7.3) - 2026-10-25

- fix(deps): upgrade setuptools to 84.2.1 to fix Windows path traversal ([bcdeddb](https://github.com/call518/MCP-Airflow-API/commit/bcdeddb267d505c3b03dea45ee066701407d8258))
- ci(deps): bump filelock from 3.29.0 to 4.2.1 ([f7ac0a6](https://github.com/call518/MCP-Airflow-API/commit/f7ac0a6d9a494f0e28c9e0c79467baea6483e597))
- ci(deps): bump virtualenv from 21.14.9 to 21.14.13 ([9958f0e](https://github.com/call518/MCP-Airflow-API/commit/9958f0e07a80d0ec9852f036d1305b4b09b70246))
- ci(deps): bump fastmcp from 3.2.0 to 3.4.10 ([0fe0b08](https://github.com/call518/MCP-Airflow-API/commit/0fe0b08eb3c1e5aaeaf7b2e10f4c86097c03ffce))

## [3.7.2](https://github.com/call518/MCP-Airflow-API/compare/3.7.1...3.7.2) - 2026-10-24

- docs: remove release automation details from README ([dc6d9a9](https://github.com/call518/MCP-Airflow-API/commit/dc6d9a908503dec6216c9f7240c4416bbee3d618))

## [3.7.1](https://github.com/call518/MCP-Airflow-API/compare/3.7.0...3.7.1) - 2026-10-24

- ci: automate tag-based package publishing and GitHub releases ([5aa218c](https://github.com/call518/MCP-Airflow-API/commit/5aa218ce0b8065f2d17857617666ffc06cee7bac))
- fix(deps): upgrade certifi to 2026.10.23 to resolve security alert ([9f49715](https://github.com/call518/MCP-Airflow-API/commit/9f497156eaaa8abbd929c29cf5964886977ac634))
- ci(deps): bump virtualenv from 21.7.13 to 21.14.9 ([b3c9681](https://github.com/call518/MCP-Airflow-API/commit/b3c968111b2a2678dfb630700143c2448fc93023))
- ci(deps): bump opentelemetry-api from 1.40.0 to 1.45.1 ([123c005](https://github.com/call518/MCP-Airflow-API/commit/123c005fb5683d145a0e3ce8b5585fe0aa02a8d9))
- ci(deps): bump aiohttp from 3.14.3 to 3.14.4 ([017b90b](https://github.com/call518/MCP-Airflow-API/commit/017b90bdd407a437ef7e232a76a512701036d67f))
- ci(deps): bump mcp from 1.28.1 to 1.30.0 ([df4c360](https://github.com/call518/MCP-Airflow-API/commit/df4c3604b1af4b443924fcaa81838a0d4585b52e))

## [3.7.0](https://github.com/call518/MCP-Airflow-API/compare/3.6.9...3.7.0) - 2026-10-13

- docs: improve MCP tool parameter descriptions and documentation (Suggested-by: vishalhabib99 - https://github.com/call518/MCP-PostgreSQL-Ops/pull/71) ([54bc458](https://github.com/call518/MCP-Airflow-API/commit/54bc458018563389280a088da27fcc55f2bf5278))

## [3.6.9](https://github.com/call518/MCP-Airflow-API/compare/3.6.8...3.6.9) - 2026-10-09

- ci(deps): bump virtualenv from 21.2.4 to 21.7.13 ([40f4774](https://github.com/call518/MCP-Airflow-API/commit/40f4774ddc8a49e1570931faa452854910ceaa30))
- ci(deps): bump urllib3 from 2.7.0 to 2.8.0 ([838589c](https://github.com/call518/MCP-Airflow-API/commit/838589cfc80b97271228c00abf6a47401a0d879a))
- ci(deps): bump pyjwt from 2.13.0 to 2.15.0 ([3d480b4](https://github.com/call518/MCP-Airflow-API/commit/3d480b4d89e43cf4e731be3835e97a954d04bd55))
- ci(deps): bump anyio from 4.11.0 to 4.14.2 ([2aa7997](https://github.com/call518/MCP-Airflow-API/commit/2aa799759af8509fcc8c720e40462c6cb1e7e40a))
- Fix DeepWiki Badge Image ([e8afd80](https://github.com/call518/MCP-Airflow-API/commit/e8afd803e7e6f6cfa7e111bf037926dc6c0edd00))

## [3.6.8](https://github.com/call518/MCP-Airflow-API/compare/3.6.7...3.6.8) - 2026-09-14

- Fix setuptools security alert and restore prompt tests ([b197c2b](https://github.com/call518/MCP-Airflow-API/commit/b197c2bf56b3ece01bdc0133e35215612ad7fcf7))
- ci(deps): bump cryptography from 48.0.1 to 50.0.0 ([812189f](https://github.com/call518/MCP-Airflow-API/commit/812189f51ed1749dd7e3f826d274cf1a40c646e2))
- ci(deps): bump aiohttp from 3.14.1 to 3.14.3 ([eaeff6c](https://github.com/call518/MCP-Airflow-API/commit/eaeff6c5495afa5e044241116c774604df6a354d))
- ci(deps): bump actions/setup-python from 6 to 7 ([206d0d6](https://github.com/call518/MCP-Airflow-API/commit/206d0d6eb43658c134f99c102fba14433a12673c))
- ci(deps): bump mcp from 1.26.0 to 1.28.1 ([ec32d21](https://github.com/call518/MCP-Airflow-API/commit/ec32d21b9f4e84eefec14184c5aabae667208aa9))

## [3.6.7](https://github.com/call518/MCP-Airflow-API/compare/3.6.6...3.6.7) - 2026-07-04

- ci(deps): bump actions/checkout from 6 to 7 ([1be367c](https://github.com/call518/MCP-Airflow-API/commit/1be367cdb8f4a71ed7a2a8d0df81595049fdbf26))
- Bump starlette from 0.49.1 to 1.3.1 ([1f68589](https://github.com/call518/MCP-Airflow-API/commit/1f685894a432b5dff4909e710b34eeb9ad508cf6))
- Bump aiohttp from 3.13.4 to 3.14.1 ([0d66cec](https://github.com/call518/MCP-Airflow-API/commit/0d66cec172d70d2f0cc9c02514393bff5797f42f))
- Bump cryptography from 46.0.7 to 48.0.1 ([6826c88](https://github.com/call518/MCP-Airflow-API/commit/6826c884a24931cc777b7838d87a59b0253bb7cb))
- Bump python-multipart from 0.0.26 to 0.0.31 ([ab36f19](https://github.com/call518/MCP-Airflow-API/commit/ab36f19c31034a9f394d1d020e4b623c1959bbc5))
- Bump pyjwt from 2.12.1 to 2.13.0 ([5a12fdd](https://github.com/call518/MCP-Airflow-API/commit/5a12fddab69904fda13955a2a4cc08f92be3962f))
- Bump idna from 3.10 to 3.15 ([3acab84](https://github.com/call518/MCP-Airflow-API/commit/3acab84fb25f275eea92fecc126a81f59737af0c))
- Bump authlib from 1.6.11 to 1.6.12 ([dd725fb](https://github.com/call518/MCP-Airflow-API/commit/dd725fb0b046ec616cd33622c4b895f052e1cddf))
- Bump urllib3 from 2.6.3 to 2.7.0 ([62f705d](https://github.com/call518/MCP-Airflow-API/commit/62f705d59bb4e053648608f40005b4af8e4018fb))

## [3.6.6](https://github.com/call518/MCP-Airflow-API/compare/3.6.5...3.6.6) - 2026-04-30

- Update versioning scheme in pyproject.toml for setuptools\_scm configuration ([99d64fe](https://github.com/call518/MCP-Airflow-API/commit/99d64fe50ea50d0b79a87dbfef21993738e6d96e))
- Remove Smithery badge from README.md ([3e92fbb](https://github.com/call518/MCP-Airflow-API/commit/3e92fbb4ff45385c505e697462ccb123b8f9b0df))
- Update dependencies in pyproject.toml and uv.lock to include pre-commit and related packages ([2920508](https://github.com/call518/MCP-Airflow-API/commit/2920508e8790fd8092e8ff97ef0e6c208530c741))

## [3.6.5](https://github.com/call518/MCP-Airflow-API/compare/3.6.4...3.6.5) - 2026-04-25

- Refactor PyPI publish workflow and update dependencies in pyproject.toml and uv.lock ([aa3d1e0](https://github.com/call518/MCP-Airflow-API/commit/aa3d1e007d28119c459b1545d56f45c7bbfa6850))

## [3.6.4](https://github.com/call518/MCP-Airflow-API/compare/3.6.3...3.6.4) - 2026-04-23

- Bump python-dotenv from 1.1.1 to 1.2.2 ([677d0f2](https://github.com/call518/MCP-Airflow-API/commit/677d0f28edea746c2e8a5472c6830ae3a384ea77))

## [3.6.3](https://github.com/call518/MCP-Airflow-API/compare/3.6.2...3.6.3) - 2026-04-17

- Bump authlib from 1.6.9 to 1.6.11 ([2147c1e](https://github.com/call518/MCP-Airflow-API/commit/2147c1ef0a0a44015b16adcfd1581d74f31f4c24))
- Bump python-multipart from 0.0.22 to 0.0.26 ([b879174](https://github.com/call518/MCP-Airflow-API/commit/b879174312134bf8d9dcd5e3ec4e85f57b637c23))

## [3.6.2](https://github.com/call518/MCP-Airflow-API/compare/3.6.1...3.6.2) - 2026-04-14

- Bump cryptography from 46.0.5 to 46.0.7 ([4263ea5](https://github.com/call518/MCP-Airflow-API/commit/4263ea504830f01e1fda179ec6b4d2e9c0425bf0))
- Bump aiohttp from 3.13.3 to 3.13.4 ([0478684](https://github.com/call518/MCP-Airflow-API/commit/04786842039938d495a98d665b0e324d1151827c))
- Bump fastmcp from 2.14.2 to 3.2.0 ([1bec1df](https://github.com/call518/MCP-Airflow-API/commit/1bec1dfb19b714a6e2d6d859a94a33fa33d3507f))
- Bump pygments from 2.19.2 to 2.20.0 ([95c4a76](https://github.com/call518/MCP-Airflow-API/commit/95c4a76d86f2bfad2d70c35fc2413ea2cbe32b2d))

## [3.6.1](https://github.com/call518/MCP-Airflow-API/compare/3.6.0...3.6.1) - 2026-03-27

- Bump requests from 2.32.5 to 2.33.0 ([e5be22d](https://github.com/call518/MCP-Airflow-API/commit/e5be22d5ea85bb854d7beb1dc92f6ab79dfe6337))

## [3.6.0](https://github.com/call518/MCP-Airflow-API/compare/3.5.9...3.6.0) - 2026-03-18

- Bump authlib from 1.6.7 to 1.6.9 ([ea3bcd0](https://github.com/call518/MCP-Airflow-API/commit/ea3bcd0ae9bc4d76fa8e746961f7b22529bedfc0))
- Bump fastmcp from 2.14.0 to 2.14.2 ([2ea6260](https://github.com/call518/MCP-Airflow-API/commit/2ea6260b99445714df4d59464398c4b35e560d2c))

## [3.5.9](https://github.com/call518/MCP-Airflow-API/compare/3.5.8...3.5.9) - 2026-03-15

- Bump starlette from 0.48.0 to 0.49.1 ([9aa62fa](https://github.com/call518/MCP-Airflow-API/commit/9aa62fa41b83689c5af79f1298e9a3cafbb1e50d))
- Bump fastmcp from 2.12.3 to 2.14.0 ([0123478](https://github.com/call518/MCP-Airflow-API/commit/01234784b1c1fc7ab834e01f47476947afa0e0f1))

## [3.5.8](https://github.com/call518/MCP-Airflow-API/compare/3.5.7...3.5.8) - 2026-03-15

- Bump python-multipart from 0.0.20 to 0.0.22 ([307525b](https://github.com/call518/MCP-Airflow-API/commit/307525b41144d1e8624770f5ae325eaf375c57f2))
- Bump urllib3 from 2.5.0 to 2.6.3 ([30ec3da](https://github.com/call518/MCP-Airflow-API/commit/30ec3da0e99beffb4cef7648d7728a082f80b1dd))
- Bump aiohttp from 3.12.15 to 3.13.3 ([8f577b9](https://github.com/call518/MCP-Airflow-API/commit/8f577b9778e3e69cc55c6ee9afee0e25d6d1c2e4))
- Bump werkzeug from 3.1.1 to 3.1.6 ([db54fcd](https://github.com/call518/MCP-Airflow-API/commit/db54fcdd73647411e0388b8d512fb0658f201b66))
- Bump cryptography from 46.0.1 to 46.0.5 ([b379589](https://github.com/call518/MCP-Airflow-API/commit/b3795899cb22e769bcfd95cedd6bd93476ab6fff))
- Bump authlib from 1.6.4 to 1.6.7 ([90f8eb8](https://github.com/call518/MCP-Airflow-API/commit/90f8eb83ad83649d1946b002fd30cd3d2ac842d8))

## [3.5.7](https://github.com/call518/MCP-Airflow-API/compare/3.5.6...3.5.7) - 2026-03-09

- ci(deps): bump actions/download-artifact from 7 to 8 ([93e0fde](https://github.com/call518/MCP-Airflow-API/commit/93e0fded5250fae29071743833343f84d36591d3))
- ci(deps): bump actions/upload-artifact from 6 to 7 ([73d6911](https://github.com/call518/MCP-Airflow-API/commit/73d6911e02a19d61dbe288cc94b009e5c7a2f5f2))
- fix(.gitignore): add pattern to ignore swap files (\*.swp) ([8110d93](https://github.com/call518/MCP-Airflow-API/commit/8110d9322b92f9f5a40364ba924edf9ea3f86580))

## [3.5.6](https://github.com/call518/MCP-Airflow-API/compare/3.5.5...3.5.6) - 2026-02-25

- refactor(mcp\_main): streamline authentication setup and improve argument parsing ([1259d3f](https://github.com/call518/MCP-Airflow-API/commit/1259d3fca55a6cd8ce8a180dc0b2e4bd3c215ed2))

## [3.5.5](https://github.com/call518/MCP-Airflow-API/compare/3.5.4...3.5.5) - 2026-02-12

- feat(pre-commit): add gitleaks configuration to .pre-commit-config.yaml for secret detection ([be5d504](https://github.com/call518/MCP-Airflow-API/commit/be5d504d742f0142f1f18e4829e949600d1e029c))

## [3.5.4](https://github.com/call518/MCP-Airflow-API/compare/3.5.3...3.5.4) - 2026-01-27

- fix(docker): update OpenWebUI image version to 0.7.2 in docker-compose.yml and add configuration note in README.md ([1384902](https://github.com/call518/MCP-Airflow-API/commit/1384902ef43963726a8276ddc5c2e9f30bcff9c9))

## [3.5.3](https://github.com/call518/MCP-Airflow-API/compare/3.5.2...3.5.3) - 2026-01-27

- fix(docker): streamline image build and tagging process in build-mcp-server-docker-image.sh and build-mcpo-server-docker-image.sh ([d6d4244](https://github.com/call518/MCP-Airflow-API/commit/d6d4244e6a34e28a989fcc22156f9fa7ef4cfe7a))

## [3.5.2](https://github.com/call518/MCP-Airflow-API/compare/3.5.1...3.5.2) - 2025-12-16

- ci(deps): bump actions/download-artifact from 6 to 7 ([42ca03d](https://github.com/call518/MCP-Airflow-API/commit/42ca03d0f5d0e9ac1ef2204d5b889df6e58063e8))
- ci(deps): bump actions/upload-artifact from 5 to 6 ([0305cf8](https://github.com/call518/MCP-Airflow-API/commit/0305cf841bdadd8ee651c42bb17ee29c100dacef))
- ci(deps): bump actions/checkout from 5 to 6 ([c7a0ef9](https://github.com/call518/MCP-Airflow-API/commit/c7a0ef9fce05320f9821397dfcb5b71737fc718d))
- Add funding option for Buy Me a Coffee ([b65d5e0](https://github.com/call518/MCP-Airflow-API/commit/b65d5e04f1d6a322df7274ebbc30cad517869737))

## [3.5.1](https://github.com/call518/MCP-Airflow-API/compare/3.5.0...3.5.1) - 2025-10-27

- ci(deps): bump actions/upload-artifact from 4 to 5 ([54f3e7a](https://github.com/call518/MCP-Airflow-API/commit/54f3e7a9fa122b1b8da80d40e2d8f31d16773882))
- ci(deps): bump actions/download-artifact from 5 to 6 ([9087ad6](https://github.com/call518/MCP-Airflow-API/commit/9087ad6b572be52de577e4cf7b6e8d0c04bf1100))

## [3.5.0](https://github.com/call518/MCP-Airflow-API/compare/3.4.1...3.5.0) - 2025-10-04

- Update Name of MCP-Server ([832beb6](https://github.com/call518/MCP-Airflow-API/commit/832beb66dfae04e007cda15a9f091580ef372218))

## [3.4.1](https://github.com/call518/MCP-Airflow-API/compare/3.4.0...3.4.1) - 2025-10-04

- OpenWebUI 도커이미지 버전 고정 :  main -\> 0.6.22 ([f36b3e3](https://github.com/call518/MCP-Airflow-API/commit/f36b3e3e0038c50db575122f56a267fdc6437595))

## [3.4.0](https://github.com/call518/MCP-Airflow-API/compare/3.3.2...3.4.0) - 2025-09-29

- Airflow API v1 및 API v2 미구현 Get API들 추가 구현/보완 (단 PUT/DELETE 등은 안전상 의도적으로 제외함) - API 지원 현황 내역 파일 api\_coverage\_analysis.md 추가 ([14ca570](https://github.com/call518/MCP-Airflow-API/commit/14ca570bbd396aa299206aa9824bbcdcc3e8baf8))
- Update README.md ([903754c](https://github.com/call518/MCP-Airflow-API/commit/903754cbd935ce706c9e64a1247f82f6f2c2f677))

## [3.3.2](https://github.com/call518/MCP-Airflow-API/compare/3.3.1...3.3.2) - 2025-09-29

- Airflow3.x Get Health API(v2) 오동작 버그 수정 ([46e6e88](https://github.com/call518/MCP-Airflow-API/commit/46e6e8854e69778a221ddcbe78e413a1041107b6))
- Update README.md - Adding Custom Tools ([1cc645e](https://github.com/call518/MCP-Airflow-API/commit/1cc645ed55975b11e0eaa262a09047a23aadf93f))
- Update Badges ([12bf7b5](https://github.com/call518/MCP-Airflow-API/commit/12bf7b56c8370ebdd49d865af44815668b2df066))
- Add PyPi Badges ([b8709d0](https://github.com/call518/MCP-Airflow-API/commit/b8709d019c9a10befb4034d805145852ab46e183))

## [3.3.1](https://github.com/call518/MCP-Airflow-API/compare/3.3.0...3.3.1) - 2025-09-24

- Remove Smithery.ai ([8a0be9a](https://github.com/call518/MCP-Airflow-API/commit/8a0be9ab8775f85132abecd634cfd5d4028aee69))

## [3.3.0](https://github.com/call518/MCP-Airflow-API/compare/3.2.0...3.3.0) - 2025-09-24

- Smithery.ai 배치 추가 ([91dd261](https://github.com/call518/MCP-Airflow-API/commit/91dd26169d0b7e4bd4c0e0998199317b4991926f))
- Smithery.ai 배포 추가 ([32d0a8d](https://github.com/call518/MCP-Airflow-API/commit/32d0a8ddfa665790be8925449c532740e201a1b1))
- Testing Smithery.ai ([87beed0](https://github.com/call518/MCP-Airflow-API/commit/87beed05f63050c10f921f16551ce4dc884ce495))
- Update README.md - Remove Stars List ([fed3f47](https://github.com/call518/MCP-Airflow-API/commit/fed3f47954925a8009ce48de3b5a93dbf5bd1419))

## [3.2.0](https://github.com/call518/MCP-Airflow-API/compare/3.1.5...3.2.0) - 2025-09-24

- Upgrade Runtime Python Version : 3.11 -\> 3.12 ([0fbf642](https://github.com/call518/MCP-Airflow-API/commit/0fbf6420eee3746df73b55fef5362490843df608))

## [3.1.5](https://github.com/call518/MCP-Airflow-API/compare/3.1.4...3.1.5) - 2025-09-20

- Update docerk-compose : Add "env\_file: .env" ([8bd6615](https://github.com/call518/MCP-Airflow-API/commit/8bd66154dc9bf5373bacf422264140e64e963657))

## [3.1.4](https://github.com/call518/MCP-Airflow-API/compare/3.1.3...3.1.4) - 2025-09-19

- scripts/mcp-server-docker-cmd.sh 환경변수 출력 업데이트 ([67acfe7](https://github.com/call518/MCP-Airflow-API/commit/67acfe741bcc7d1d5f36006a7925d79afb1568de))
- Update README.md ([db12389](https://github.com/call518/MCP-Airflow-API/commit/db12389f39556cc46bd4d50ebb19840e978d1c02))
- Update README.md ([3fe12b5](https://github.com/call518/MCP-Airflow-API/commit/3fe12b5ce9a97945973aa34d6128d54ac37b3006))

## [3.1.3](https://github.com/call518/MCP-Airflow-API/compare/3.1.2...3.1.3) - 2025-09-17

- Update docker-compose - Add healthcheck ([e3247a8](https://github.com/call518/MCP-Airflow-API/commit/e3247a84650da38856a34f957dd8c3abb12e5299))

## [3.1.2](https://github.com/call518/MCP-Airflow-API/compare/3.1.1...3.1.2) - 2025-09-13

- Enable host.docker.internal ([87761d4](https://github.com/call518/MCP-Airflow-API/commit/87761d4a34887ebdd4d879273b02dfa67b2857bd))

## [3.1.1](https://github.com/call518/MCP-Airflow-API/compare/3.1.0...3.1.1) - 2025-09-08

- Update README.md ([6d8da05](https://github.com/call518/MCP-Airflow-API/commit/6d8da058ec2071dcc129de5523bca22925449193))
- Add Flow Diagram of Quickstart ([7f6bfb2](https://github.com/call518/MCP-Airflow-API/commit/7f6bfb2a35a828a30ba262d310647f80467ef1a8))

## [3.1.0](https://github.com/call518/MCP-Airflow-API/compare/3.0.9...3.1.0) - 2025-09-08

- ci(deps): bump actions/setup-python from 5 to 6 ([84b0a54](https://github.com/call518/MCP-Airflow-API/commit/84b0a54de6830ee4baef20c02a3b5cfb9a465732))

## [3.0.9](https://github.com/call518/MCP-Airflow-API/compare/3.0.8...3.0.9) - 2025-09-07

- Enhance remote authentication settings in configuration files and scripts; update README and add .env.template. Affected files: .env.example, README.md, build-mcp-server-docker-image.sh, build-mcpo-server-docker-image.sh, run-mcp-inspector-local.sh, run-mcp-inspector-pypi.sh, scripts/mcp-server-docker-cmd.sh, src/mcp\_airflow\_api/mcp\_main.py, .env.template. ([2712f3c](https://github.com/call518/MCP-Airflow-API/commit/2712f3ca4635134699a2a56348cdb92c80e2e229))

## [3.0.8](https://github.com/call518/MCP-Airflow-API/compare/3.0.7...3.0.8) - 2025-09-07

- Refactor MCP Inspector scripts to improve environment loading and package checks; update fastmcp dependency version. Affected files: run-mcp-inspector-local.sh, run-mcp-inspector-pypi.sh, src/mcp\_airflow\_api/\_\_main\_\_.py, uv.lock. ([3c65acc](https://github.com/call518/MCP-Airflow-API/commit/3c65acc957cecc7e3362f18348b35688c8c39d39))
- Update README.md to add "Use Cases in Action" section. Affected file: README.md. ([6ec4d3f](https://github.com/call518/MCP-Airflow-API/commit/6ec4d3f4606649eb56dcf13bbe39a29f12068007))

## [3.0.7](https://github.com/call518/MCP-Airflow-API/compare/3.0.6...3.0.7) - 2025-09-07

- Refactor environment variable names and update related scripts for consistency ([8ad1132](https://github.com/call518/MCP-Airflow-API/commit/8ad1132bd1407d8d09c09900b3e25b15549278a9))

## [3.0.6](https://github.com/call518/MCP-Airflow-API/compare/3.0.5...3.0.6) - 2025-09-06

- Refactor mcp-server-docker-cmd.sh to use mcp\_airflow\_api as the main entry point and update imports in mcp\_main.py. Affected files: scripts/mcp-server-docker-cmd.sh, src/mcp\_airflow\_api/mcp\_main.py, src/mcp\_airflow\_api/\_\_main\_\_.py. ([b82addb](https://github.com/call518/MCP-Airflow-API/commit/b82addb461c9bc119693dbff18ea7939ecf952ed))
- Add logging for REMOTE\_AUTH\_ENABLE in mcp-server-docker-cmd.sh. Affected file: scripts/mcp-server-docker-cmd.sh. Generated by Copilot. ([de1031d](https://github.com/call518/MCP-Airflow-API/commit/de1031df2afbea115cc472a1c2d394af06ba91c7))
- Refactor mcp-config.json.http to include headers with Bearer token for airflow-api. Affected file: mcp-config.json.http. Generated by Copilot. ([4c04939](https://github.com/call518/MCP-Airflow-API/commit/4c0493974294047cf1113eb01678049e9bb2d0d2))

## [3.0.5](https://github.com/call518/MCP-Airflow-API/compare/3.0.4...3.0.5) - 2025-09-06

- Add Feature - Bearer Auth Token to MCP-Server ([c045914](https://github.com/call518/MCP-Airflow-API/commit/c045914ea883f64ea0723cf7d2585011e6728bca))

## [3.0.4](https://github.com/call518/MCP-Airflow-API/compare/3.0.3...3.0.4) - 2025-09-06

- Refactor MCP-Airflow-API to use mcp\_main.py as the main entry point, replacing airflow\_api.py and updating related configurations and scripts. Affected files: .github/copilot-instructions.md, README.md, mcp-config.json.stdio, pyproject.toml, run-mcp-inspector-local.sh, run-mcp-inspector-pypi.sh, scripts/mcp-server-docker-cmd.sh, src/mcp\_airflow\_api/\_\_init\_\_.py, src/mcp\_airflow\_api/prompt\_template.md, tests/test\_prompt\_template.py, src/mcp\_airflow\_api/mcp\_main.py. Generated by Copilot. ([fa37bc7](https://github.com/call518/MCP-Airflow-API/commit/fa37bc7e143a33d94a8c1adf9eb85d25da613400))

## [3.0.3](https://github.com/call518/MCP-Airflow-API/compare/3.0.2...3.0.3) - 2025-09-05

- Remove Smithery.ai files ([404e4f1](https://github.com/call518/MCP-Airflow-API/commit/404e4f169beaaa3127e61d34f28b836a135c5ffc))

## [3.0.2](https://github.com/call518/MCP-Airflow-API/compare/3.0.1...3.0.2) - 2025-09-05

- Refactor docker-compose.yml and remove deprecated v1 and v2 tools files - Updated AIRFLOW\_API\_URL formatting in docker-compose.yml - Deleted common.py, v1\_tools\_new.py, and v2\_tools\_new.py as they are no longer needed ([32ab71c](https://github.com/call518/MCP-Airflow-API/commit/32ab71c9917048717449674b711ee557dd938af2))

## [3.0.1](https://github.com/call518/MCP-Airflow-API/compare/3.0.0...3.0.1) - 2025-09-05

- Refactor logging configuration to use MCP\_LOG\_LEVEL instead of AIRFLOW\_LOG\_LEVEL across multiple files ([3bb4456](https://github.com/call518/MCP-Airflow-API/commit/3bb4456af73e0d5d4dda9b7f5dbef841e0ee1b58))
- Remove redundant section header for multiple Airflow clusters in README.md ([c35bda0](https://github.com/call518/MCP-Airflow-API/commit/c35bda04d1c3f5802c50cd5c9d3482d34c3901fd))

## [3.0.0](https://github.com/call518/MCP-Airflow-API/compare/2.0.6...3.0.0) - 2025-09-05

- Add comprehensive prompt templates for Airflow cluster monitoring, troubleshooting, and DAG analysis in airflow\_api.py ([d9543e8](https://github.com/call518/MCP-Airflow-API/commit/d9543e8f833add68e66a9b3598c33178322c7e95))
- Update README.md to reflect support for Airflow 2.x and 3.x in Docker-Compose setup ([d838186](https://github.com/call518/MCP-Airflow-API/commit/d8381869eb6ea848c534a5a4c86d6e5c8d391ad5))
- Implement common tools for v1 and v2 APIs in common\_tools.py, including 43 tools for DAG management, event logging, import error handling, analysis, system information, pool management, task instance management, variable management, XCom management, and connection management. ([1eea505](https://github.com/call518/MCP-Airflow-API/commit/1eea505aa62513f8fe8aa6f40bcbae214068cb93))
- Add API version '/api/v2' for Airflow-3.x ([fde431d](https://github.com/call518/MCP-Airflow-API/commit/fde431d5f6e0ade694190b9eafc35d5a44a2dfdd))

## [2.0.6](https://github.com/call518/MCP-Airflow-API/compare/2.0.5...2.0.6) - 2025-09-04

- Update internal port from 8080 to 8000 in configuration files and documentation ([761c32a](https://github.com/call518/MCP-Airflow-API/commit/761c32ae35668113216a52298275f266fb3b819e))
- Add Google Analytics tracking code ([5239596](https://github.com/call518/MCP-Airflow-API/commit/5239596aa68e74a131c790cfad9b6648817c1d7b))
- Add remote theme configuration to \_config.yml ([3b052fc](https://github.com/call518/MCP-Airflow-API/commit/3b052fcfd61c4ff24a2df5919d7234e3615caec5))
- Delete \_includes directory ([115e651](https://github.com/call518/MCP-Airflow-API/commit/115e6517bd2c2edc9f14ca75fc2feb30e9c8e0e0))
- Delete \_config.yml ([fbace2f](https://github.com/call518/MCP-Airflow-API/commit/fbace2f1fe19a53cefe9cc8c2d1434da513682f7))
- Add Google Analytics tracking script ([7f1ddd2](https://github.com/call518/MCP-Airflow-API/commit/7f1ddd2bd32f1cb52fb98cbba86b346b6b25792b))
- Simplify Google Analytics configuration ([b8e30a2](https://github.com/call518/MCP-Airflow-API/commit/b8e30a227b275ccdef72895b015f4570eafd442b))
- Add Google Analytics configuration ([03e6905](https://github.com/call518/MCP-Airflow-API/commit/03e6905f45f61375fddb48388afe5fbd79fe5dfd))
- ci(deps): bump actions/checkout from 4 to 5 ([39af381](https://github.com/call518/MCP-Airflow-API/commit/39af3810b32988f50ee48a343676aa97002a320f))
- Update actions/checkout version to v5 in pypi-publish.yml for improved functionality. ([e75bd30](https://github.com/call518/MCP-Airflow-API/commit/e75bd3003fdb3faeb907a8ca765ae79d59fe32aa))
- Remove redundant configuration for GitHub Actions in dependabot.yml ([5b5caf6](https://github.com/call518/MCP-Airflow-API/commit/5b5caf62594399cc145478e0d7cfb70632f7fb98))
- Remove redundant configuration for GitHub Actions in dependabot.yml ([0ae0100](https://github.com/call518/MCP-Airflow-API/commit/0ae01001223ddf611dc687422b9324fbafdf8ee8))
- Update README.md ([ac73b57](https://github.com/call518/MCP-Airflow-API/commit/ac73b57670ddccd7fc02b7513c536f06710af249))
- Refactor README.md header for improved clarity and formatting ([24de0bc](https://github.com/call518/MCP-Airflow-API/commit/24de0bcd2a1489b85523a72374878234136d571a))
- Remove stargazers and forkers badges from README.md for improved clarity ([257f077](https://github.com/call518/MCP-Airflow-API/commit/257f07728dec360ee8f1e5a7e44e6fc3388b3d8d))
- Add stargazers and forkers badges to README.md for enhanced visibility ([8e635a5](https://github.com/call518/MCP-Airflow-API/commit/8e635a5f01c26d6ad64eb0f66734f55035ec00b0))
- Remove Table of Contents section from README.md for improved clarity ([0c1054f](https://github.com/call518/MCP-Airflow-API/commit/0c1054fcd8c3369cce244c40d69d560f235384ed))
- Add DeepWiki badge to README.md for enhanced visibility ([25ada9e](https://github.com/call518/MCP-Airflow-API/commit/25ada9e1bd46fa2efa27ba9772a244806ce1735b))

## [2.0.5](https://github.com/call518/MCP-Airflow-API/compare/2.0.4...2.0.5) - 2025-08-24

- Fix cluster naming inconsistency in Docker Compose configuration for Airflow setup ([460c8a4](https://github.com/call518/MCP-Airflow-API/commit/460c8a4a76c7b90575fd5c5af5a8b6a4334f90bc))

## [2.0.4](https://github.com/call518/MCP-Airflow-API/compare/2.0.3...2.0.4) - 2025-08-24

- Refactor README.md to enhance clarity and organization of installation and usage sections ([b13ee21](https://github.com/call518/MCP-Airflow-API/commit/b13ee21f5ad361e13c25b3f341f583e45d5c1a1f))

## [2.0.3](https://github.com/call518/MCP-Airflow-API/compare/2.0.2...2.0.3) - 2025-08-24

- Renewal README.md ([83b4810](https://github.com/call518/MCP-Airflow-API/commit/83b48102d047d01b32c594498cfd20a4258ec277))
- Update README.md to clarify setup instructions for Ollama or OpenAI ([995479e](https://github.com/call518/MCP-Airflow-API/commit/995479e86884a88467e92f33c1e4a528764383b0))
- Update README.md to include note about using Airflow-Docker-Compose for environment setup ([9be5255](https://github.com/call518/MCP-Airflow-API/commit/9be52554d7cb717784d96612f9d4b040ea1daa88))
- Update README.md ([0d3582d](https://github.com/call518/MCP-Airflow-API/commit/0d3582df07da0ddc225b5601f04a22a92825e671))
- Add BuyMeACoffee badge to README.md for user support ([06e7de9](https://github.com/call518/MCP-Airflow-API/commit/06e7de956405ec6a8ab842c4257021693efba9f7))
- Add example queries and use cases to README.md for enhanced user guidance ([a9e91bc](https://github.com/call518/MCP-Airflow-API/commit/a9e91bcccdb96bb1c1651f2a1cea30fa2263c807))
- Update Icon ([ae60d3f](https://github.com/call518/MCP-Airflow-API/commit/ae60d3f11ad0ed4ca0668bbb4d7981c5ef944c76))

## [2.0.2](https://github.com/call518/MCP-Airflow-API/compare/2.0.1...2.0.2) - 2025-08-23

- Update README.md for improved QuickStart instructions and environment setup clarity. ([d3177e3](https://github.com/call518/MCP-Airflow-API/commit/d3177e3b9e3dbf59c9d09ce9824aa5f3e2f75696))

## [2.0.1](https://github.com/call518/MCP-Airflow-API/compare/2.0.0...2.0.1) - 2025-08-23

- Fix duplicate arguments in MCP server startup command in mcp-server-docker-cmd.sh. ([531021e](https://github.com/call518/MCP-Airflow-API/commit/531021ed28a90fe3c7be7bfaed75904c2f344250))

## [2.0.0](https://github.com/call518/MCP-Airflow-API/compare/1.3.8...2.0.0) - 2025-08-23

- \[UPDATE\] 메인 설정파일 .env 하나로 모든 설정을 통합하는 방식으로 개선. ([fe72c32](https://github.com/call518/MCP-Airflow-API/commit/fe72c3282d2c642d03a668d55d29dcd0c09a5c79))
- Update README.md for Contributing ([f30e37e](https://github.com/call518/MCP-Airflow-API/commit/f30e37e1cd7715e448fc254cb678150bb52541cf))
- Update Badges ([ce52da1](https://github.com/call518/MCP-Airflow-API/commit/ce52da1f998e112b7347ee106b28a566ddd1a375))
- Add Badges ([cc727a8](https://github.com/call518/MCP-Airflow-API/commit/cc727a8022e764c21a1a5ee4bd2c8f5c98979d71))
- Add .github/copilot-instructions.md ([fbe05e5](https://github.com/call518/MCP-Airflow-API/commit/fbe05e5d68849aa6c32fcc6800cefbda6e9315e1))
- Delete mcp-config.json ([b261575](https://github.com/call518/MCP-Airflow-API/commit/b26157564d73c8ac180f7e228ef69a9486bf8bf1))

## [1.3.8](https://github.com/call518/MCP-Airflow-API/compare/1.3.7...1.3.8) - 2025-08-20

- Delete test files - convert\_to\_async.py, fix\_double\_await.py ([4490f7e](https://github.com/call518/MCP-Airflow-API/commit/4490f7e18bfa4858a4cb684f2a8ebb4cf1a18917))

## [1.3.7](https://github.com/call518/MCP-Airflow-API/compare/1.3.6...1.3.7) - 2025-08-20

- Add additional real-world use case images to README.md for enhanced visualization. Generated by Copilot. ([61c1083](https://github.com/call518/MCP-Airflow-API/commit/61c108394731ac9c4e87e289ce5d6e8cfb1479fa))
- Implement code changes to enhance functionality and improve performance ([0a6437b](https://github.com/call518/MCP-Airflow-API/commit/0a6437bc8d825bb74d8547b2a339d79e86d0705e))
- Change README.md - Renewal README.md ([fbc4528](https://github.com/call518/MCP-Airflow-API/commit/fbc4528ddf3fed1ee09653b4a49de685efdbde27))
- Add real-world use case images for monitoring, debugging, and capacity management in README.md. Generated by Copilot. ([d02682a](https://github.com/call518/MCP-Airflow-API/commit/d02682aa731e8b61a39ebafb8e1b90450d609c5b))
- Fix image filename in README.md for consistency. Generated by Copilot. ([28897c6](https://github.com/call518/MCP-Airflow-API/commit/28897c608060012ef878ca336a3c6b423b93e712))
- Update README.md to enhance clarity and detail on features, usage examples, and installation instructions. Generated by Copilot. ([1e6db9f](https://github.com/call518/MCP-Airflow-API/commit/1e6db9fa6a958ed3cf904c031b180813c3fc285a))
- Change README.md - Renewal README.md ([ef39494](https://github.com/call518/MCP-Airflow-API/commit/ef39494002059c15077f25d1551eb022dde79b6d))
- Update README.md to clarify QuickStart instructions for streamable-http mode ([69971d0](https://github.com/call518/MCP-Airflow-API/commit/69971d0a3c01bee663e1a110e0db0ea65876cc2a))
- Update docker-compose.yml - resstart to unless-stopped ([0a4a3e7](https://github.com/call518/MCP-Airflow-API/commit/0a4a3e7e60a02d075bcbc43f42060d8e23a43ffe))

## [1.3.6](https://github.com/call518/MCP-Airflow-API/compare/1.3.5...1.3.6) - 2025-08-19

- Update prompt\_template.md ([fbaa905](https://github.com/call518/MCP-Airflow-API/commit/fbaa905bb08c307e22cd738247f66c294bd0cc14))

## [1.3.5](https://github.com/call518/MCP-Airflow-API/compare/1.3.4...1.3.5) - 2025-08-18

- Update README.md ([85efbe3](https://github.com/call518/MCP-Airflow-API/commit/85efbe3e950a54d8a72aa8b06f6861ab20f0113f))
- Update README.md ([4bbb479](https://github.com/call518/MCP-Airflow-API/commit/4bbb4796437cb2443ed84ac9db2db84fe035dab0))

## [1.3.4](https://github.com/call518/MCP-Airflow-API/compare/1.3.3...1.3.4) - 2025-08-18

- Update README.md ([4dd3447](https://github.com/call518/MCP-Airflow-API/commit/4dd3447af2c610fe19227a5b3ca871d474ffa4cb))
- Update README.md ([4c69270](https://github.com/call518/MCP-Airflow-API/commit/4c6927048f6943ae94158b583812e1b12834db7c))
- Update README.md ([ade2ce9](https://github.com/call518/MCP-Airflow-API/commit/ade2ce927a3619db12ad6835de1fcbcf897e26c2))
- Update README.md ([00f5e2d](https://github.com/call518/MCP-Airflow-API/commit/00f5e2ddcee630dcbcf0691235b24c97d132e86a))
- Update/Fix README.md ([b3b8891](https://github.com/call518/MCP-Airflow-API/commit/b3b88915d6b25e9deb2943bbaeae77402f3ee693))
- Update README.md - Add how to create python3.11 venv ([a0d5038](https://github.com/call518/MCP-Airflow-API/commit/a0d5038ae0b9e3dbbfb8fcb18c4a25b280026b66))

## [1.3.3](https://github.com/call518/MCP-Airflow-API/compare/1.3.2...1.3.3) - 2025-08-18

- Update/Change - requests -\> aiohttp ([810739b](https://github.com/call518/MCP-Airflow-API/commit/810739bfd85c04f755bd507688eb016f51d6fd02))

## [1.3.2](https://github.com/call518/MCP-Airflow-API/compare/1.3.1...1.3.2) - 2025-08-18

- UPDATE - Revise README and prompt template for clarity on MCP tools and logging; enhance logging setup in airflow\_api.py. Affected files: README.md, airflow\_api.py, prompt\_template.md. Generated by Copilot. ([523d51b](https://github.com/call518/MCP-Airflow-API/commit/523d51b708b729d6c3c3825937403cd8fc72e109))

## [1.3.1](https://github.com/call518/MCP-Airflow-API/compare/1.3.0...1.3.1) - 2025-08-18

- UPDATE - Comment out the step to replace mcp-config.json for PyPI in the publish workflow. Affected file: .github/workflows/pypi-publish.yml. Generated by Copilot. ([4b335c2](https://github.com/call518/MCP-Airflow-API/commit/4b335c297418ba1c5e1d463153e29021e8528032))

## [1.3.0](https://github.com/call518/MCP-Airflow-API/compare/1.2.9...1.3.0) - 2025-08-18

- UPDATE - Reintroduce run scripts for local and PyPI inspection. Affected files: run-mcp-inspector-local.sh, run-mcp-inspector-pypi.sh. Generated by Copilot. ([4e44848](https://github.com/call518/MCP-Airflow-API/commit/4e4484829e2d92b22c105d2fe079925eb7560627))

## [1.2.9](https://github.com/call518/MCP-Airflow-API/compare/1.2.0...1.2.9) - 2025-08-18

- UPDATE - Comment out the git fetch and version update commands in Dockerfile.smithery.ai. Affected file: Dockerfile.smithery.ai. Generated by Copilot. ([7603de6](https://github.com/call518/MCP-Airflow-API/commit/7603de6eb19aa7d1ea83aaf83fad02aeeac375a9))
- DELETE - Remove obsolete Dockerfiles and configuration files for airflow-api. Affected files: Dockerfile.smithery.ai.bak, Dockerfile.smithery.ai.new, mcp-config.json.local, mcp-config.json.pypi. Generated by Copilot. ([5570d7e](https://github.com/call518/MCP-Airflow-API/commit/5570d7ec684a1f9b32673dfca72a4bbe9f32bf74))

## [1.2.0](https://github.com/call518/MCP-Airflow-API/compare/1.1.9...1.2.0) - 2025-08-18

- UPDATE - Change FASTMCP\_PORT from 18002 to 8080 and add transport type options in airflow\_api.py. Affected files: Dockerfile.smithery.ai, README.md, docker-compose.yml, mcp-server-docker-cmd.sh, airflow\_api.py. Generated by Copilot. ([303b782](https://github.com/call518/MCP-Airflow-API/commit/303b78233a21648947411c04c1feda362e10dcd7))
- Revert "TEST" ([a4be2e5](https://github.com/call518/MCP-Airflow-API/commit/a4be2e54bf1dac2c4503da51cc4e93b262a4d462))
- TEST ([ca92a7c](https://github.com/call518/MCP-Airflow-API/commit/ca92a7cc825d11bc54fbef194287114272d8bf26))

## [1.1.9](https://github.com/call518/MCP-Airflow-API/compare/1.1.8...1.1.9) - 2025-08-18

- UPDATE - Enhance warning comment in docker-compose.yml for mcp-server to clarify port consistency requirements. Affected file: docker-compose.yml. Generated by Copilot. ([2e99089](https://github.com/call518/MCP-Airflow-API/commit/2e990896e196cbe0bd4272a1b7fdd4e679fcab7f))
- UPDATE - Change FASTMCP\_PORT from 18000 to 18002 for consistency across configurations. Affected files: Dockerfile.smithery.ai, docker-compose.yml, README.md, airflow\_api.py. Generated by Copilot. ([053fb44](https://github.com/call518/MCP-Airflow-API/commit/053fb4408b2a84136b98791cc61fcb3d0cc2b97f))
- UPDATE - Correct warning comment in ports section of docker-compose.yml for mcp-server to ensure consistency with mcp-config.json. Affected file: docker-compose.yml. Generated by Copilot. ([54da574](https://github.com/call518/MCP-Airflow-API/commit/54da574fc3e0d746f2cbb304c77bd6513db8f4ef))
- UPDATE - Modify .gitignore to comment out mcp-config.json and add mcp-config.json for airflow-api configuration. Affected files: .gitignore, mcp-config.json. Generated by Copilot. ([e8aad51](https://github.com/call518/MCP-Airflow-API/commit/e8aad51e8081a4b370b374bfda1cca66ae2f2731))
- UPDATE - Fix CMD syntax in Dockerfile.MCP-Server for consistent execution. Affected file: Dockerfile.MCP-Server. Generated by Copilot. ([f8738a8](https://github.com/call518/MCP-Airflow-API/commit/f8738a8ed1a4024f26c96527c7bd06e2a8f6bf00))

## [1.1.8](https://github.com/call518/MCP-Airflow-API/compare/1.1.7...1.1.8) - 2025-08-18

- UPDATE - Correct warning comment in ports section of docker-compose.yml for mcp-server to ensure consistency with mcp-config.json.http. Affected file: docker-compose.yml. Generated by Copilot. ([e3573a3](https://github.com/call518/MCP-Airflow-API/commit/e3573a35520e1eab40e72a5bad4ec65bcf8f59ff))
- UPDATE - Change default FASTMCP\_HOST environment variable from 127.0.0.1 to 0.0.0.0 for broader accessibility. Affected file: airflow\_api.py. Generated by Copilot. ([00a1010](https://github.com/call518/MCP-Airflow-API/commit/00a10100d094a854e5317028825aaaef994d84a9))

## [1.1.7](https://github.com/call518/MCP-Airflow-API/compare/1.1.6...1.1.7) - 2025-08-18

- UPDATE - Change FASTMCP\_PORT environment variable back to 18000 in Dockerfile for correct service configuration. Affected file: Dockerfile.smithery.ai. Generated by Copilot. ([c5f22a8](https://github.com/call518/MCP-Airflow-API/commit/c5f22a8b10bb8d9d870ce41e55cb3620b849ac4c))
- UPDATE - Add warning comment to ports section in docker-compose.yml for mcp-server to ensure consistency with mcp-config.json.stdio. Affected file: docker-compose.yml. Generated by Copilot. ([3ac44a2](https://github.com/call518/MCP-Airflow-API/commit/3ac44a253502c1328ba5d77c7203510379a1cfec))
- UPDATE - Change FASTMCP\_PORT environment variable from 18000 to 8000 in Dockerfile for correct service configuration. Affected file: Dockerfile.smithery.ai. Generated by Copilot. ([dc6db1c](https://github.com/call518/MCP-Airflow-API/commit/dc6db1ce932efa447ab8acbed0274cbef7ca2dd4))
- Revert "TEST FASTMCP\_PORT" ([5650ac8](https://github.com/call518/MCP-Airflow-API/commit/5650ac84a9f78a2b839674e54b06c04d52d26a20))
- Revert "TEST FASTMCP\_PORT" ([c6a0a94](https://github.com/call518/MCP-Airflow-API/commit/c6a0a94ffc6bd030cf5b230ef054179f68f21fc9))
- TEST FASTMCP\_PORT ([cd411c4](https://github.com/call518/MCP-Airflow-API/commit/cd411c429612763416ddbe160f762884eba99d3f))
- TEST FASTMCP\_PORT ([11fbb26](https://github.com/call518/MCP-Airflow-API/commit/11fbb260d0b215c5f375e687a6b9250b43fa103c))

## [1.1.6](https://github.com/call518/MCP-Airflow-API/compare/1.1.5...1.1.6) - 2025-08-18

- UPDATE - Replace Python command with bash script execution in Dockerfile for improved container startup. Affected file: Dockerfile.smithery.ai. Generated by Copilot. ([53eff2b](https://github.com/call518/MCP-Airflow-API/commit/53eff2b401c1ace1f369f099e2c9f5f57b49ff24))
- UPDATE - Refactor environment variable handling in Dockerfile and docker-compose.yml; update airflow\_api.py to use FASTMCP\_HOST. Generated by Copilot. ([60e9977](https://github.com/call518/MCP-Airflow-API/commit/60e9977e00ba91a7adc7006cc3623734e6de4ec8))
- UPDATE - Change environment variable definition for PORT in Dockerfile to improve configuration flexibility. Generated by Copilot. ([d868f97](https://github.com/call518/MCP-Airflow-API/commit/d868f974b0114d260b46a57ad3b41bee3a8ba0d7))
- UPDATE - Add missing export for FASTMCP\_HOST in mcp-server-docker-cmd.sh. Generated by Copilot. ([72ff494](https://github.com/call518/MCP-Airflow-API/commit/72ff494fcef7594530f88b8e4a6a69db0be983ac))
- UPDATE - Change environment variable reference from PORT to FASTMCP\_PORT for HTTP server configuration in airflow\_api.py. Generated by Copilot. ([b32194d](https://github.com/call518/MCP-Airflow-API/commit/b32194d79bbc632b64e582e25bdd2e6d571fab34))
- UPDATE - Refactor Dockerfile and related scripts to streamline environment variable handling and command execution. Generated by Copilot. ([8b80770](https://github.com/call518/MCP-Airflow-API/commit/8b807706666e3bbb1d1a471f74fe7c60329fb1ef))
- UPDATE - Add PYTHONPATH environment variable to Dockerfile for improved module accessibility. Generated by Copilot. ([3a8f5e6](https://github.com/call518/MCP-Airflow-API/commit/3a8f5e61361d5b4b64092274332252d38fb39e3b))
- UPDATE - Change CMD in Dockerfile to execute mcp-server-docker-cmd.sh instead of airflow\_api. Generated by Copilot. ([6440ba0](https://github.com/call518/MCP-Airflow-API/commit/6440ba04e92552fd035ed34a80519487c8ba18db))
- UPDATE - Add FASTMCP\_HOST and FASTMCP\_PORT to configuration schema in smithery.yaml for improved clarity. Generated by Copilot. ([1cb477f](https://github.com/call518/MCP-Airflow-API/commit/1cb477f42ad6f307897f62eb75158f0485e38262))
- UPDATE - Modify host logging to include FASTMCP\_HOST in server startup message for clarity. Generated by Copilot. ([fc690fc](https://github.com/call518/MCP-Airflow-API/commit/fc690fcf3a61f496bd76ce02883989e8f7fe76a7))
- UPDATE - Add FASTMCP\_HOST environment variable to mcp-server configuration for consistency. Generated by Copilot. ([c6bbf47](https://github.com/call518/MCP-Airflow-API/commit/c6bbf472bad9807f4bfde90f601c5b8786b3cbe0))
- UPDATE - Modify FASTMCP\_PORT handling to include FASTMCP\_HOST for improved server configuration. Generated by Copilot. ([2835abc](https://github.com/call518/MCP-Airflow-API/commit/2835abc71bd0226db6a7f921e26c656e76e6b099))
- UPDATE - Rename MCP\_SERVER\_PORT to FASTMCP\_PORT for consistency across Dockerfile, README, and scripts. Generated by Copilot. ([acd005f](https://github.com/call518/MCP-Airflow-API/commit/acd005f0270417fcce1588cec8161bdcb5d23b84))

## [1.1.5](https://github.com/call518/MCP-Airflow-API/compare/1.1.4...1.1.5) - 2025-08-18

- BUGFIX - Resolve confilict 'schema' varilabe name for Pydantic ([ba50df2](https://github.com/call518/MCP-Airflow-API/commit/ba50df2a0bd617cee72c0b4166c0f6af43d2d89c))
- UPDATE - Simplify MCP\_SERVER\_PORT environment variable handling in Dockerfile and airflow\_api.py for consistency. Generated by Copilot. ([96d0784](https://github.com/call518/MCP-Airflow-API/commit/96d078422caffa08ad90e8880943176c9d08dcf0))
- UPDATE - Refactor MCP\_SERVER\_PORT environment variable handling in Dockerfile and airflow\_api.py for improved clarity. Generated by Copilot. ([0c7dd8a](https://github.com/call518/MCP-Airflow-API/commit/0c7dd8a02079640db62227a69d257fb825de1276))
- REMOVE - Eliminate MCP\_SERVER\_PORT from required properties and example configuration in smithery.yaml. Generated by Copilot. ([1fb9e03](https://github.com/call518/MCP-Airflow-API/commit/1fb9e03bf62d4ce56f74986c2ac21f130f7794c1))
- UPDATE - Change default FASTMCP\_HOST value from '127.0.0.1' to '0.0.0.0' in main function for better accessibility. Generated by Copilot. ([2ffacc3](https://github.com/call518/MCP-Airflow-API/commit/2ffacc37bc9c0a23241581969122b28456ebda70))
- UPDATE - Reintroduce MCP\_SERVER\_PORT in configuration schema with description and default value. Generated by Copilot. ([adaca86](https://github.com/call518/MCP-Airflow-API/commit/adaca8639d17cf4d6b758cb53f8510d62b6f385b))
- UPDATE - Add description and default value for MCP\_SERVER\_PORT in configuration schema. Generated by Copilot. ([0049838](https://github.com/call518/MCP-Airflow-API/commit/004983877c1e2efb430d4d2a73778ca686a594ca))
- UPDATE - Remove quotes from FASTMCP\_HOST environment variable in Dockerfile.smithery.ai. Generated by Copilot. ([5be091a](https://github.com/call518/MCP-Airflow-API/commit/5be091a52cddd0ce3803174305d508042017d94d))
- UPDATE - Enclose FASTMCP\_HOST value in quotes in Dockerfile.smithery.ai. Generated by Copilot. ([23e615d](https://github.com/call518/MCP-Airflow-API/commit/23e615df7dc43220150e1d483819608ca22a45c9))
- BUGFIX - 'MCP\_SERVER\_PORT' Env and Add 'FASTMCP\_HOST 'Env ([b7f6983](https://github.com/call518/MCP-Airflow-API/commit/b7f6983fda238533e99c486e32e9ddcbd8370f40))
- UPDATE - Remove MCP\_SERVER\_PORT from configuration schema in smithery.yaml. Generated by Copilot. ([cb318bf](https://github.com/call518/MCP-Airflow-API/commit/cb318bfc98992aa8e38ea945487dd60ec0ac0bf7))
- UPDATE - Remove empty line before MCP\_SERVER\_PORT environment variable in Dockerfile.smithery.ai. Generated by Copilot. ([859ac9e](https://github.com/call518/MCP-Airflow-API/commit/859ac9e4c35cd8315937d2e57ff88bb86895952f))
- UPDATE - Restore FASTMCP\_HOST environment variable in Dockerfile.smithery.ai. Generated by Copilot. ([4f516a3](https://github.com/call518/MCP-Airflow-API/commit/4f516a3e76f9ee5d0709ae151e9b9e1afee058f8))
- UPDATE - Comment out FASTMCP\_HOST environment variable in Dockerfile.smithery.ai. Generated by Copilot. ([4410d3c](https://github.com/call518/MCP-Airflow-API/commit/4410d3cdbf1ca44ce852356c7520d122f66364d7))
- UPDATE - Refactor environment variable handling in Dockerfile.smithery.ai. Generated by Copilot. ([84d08c1](https://github.com/call518/MCP-Airflow-API/commit/84d08c169ed49eec9338ea08cf168d6ab318a10e))
- UPDATE - Comment out MCP\_SERVER\_PORT environment variable in Dockerfile.smithery.ai. Generated by Copilot. ([17f103d](https://github.com/call518/MCP-Airflow-API/commit/17f103df36e2bc84a1f0dd45d9dcc841b4dbeb10))
- UPDATE - Remove unnecessary files from Docker image build and set FASTMCP\_HOST environment variable. Affected file: \`Dockerfile.smithery.ai\`. Generated by Copilot. ([a9e4203](https://github.com/call518/MCP-Airflow-API/commit/a9e42034b09b09954a10aadbca0d494c6ac8df62))
- UPDATE - Modify Dockerfile and smithery.yaml to set runtime to container and define MCP\_SERVER\_PORT environment variable. Affected files: \`Dockerfile.smithery.ai\`, \`smithery.yaml\`. Generated by Copilot. ([7d6d56a](https://github.com/call518/MCP-Airflow-API/commit/7d6d56a72e81f2b1a22083228735b59b92fec2fa))
- UPDATE - Change startCommand type from stdio to http and set endpoint to /mcp in smithery.yaml. Generated by Copilot. ([3a0a95d](https://github.com/call518/MCP-Airflow-API/commit/3a0a95d005dcd286ad3a702b5edfe90099d43f93))
- UPDATE - Add maintainer information to glama.json. Affected file: \`glama.json\`. Generated by Copilot. ([b9bbfa3](https://github.com/call518/MCP-Airflow-API/commit/b9bbfa3a33bb414aa90674e1239c41944cb384a9))

## [1.1.4](https://github.com/call518/MCP-Airflow-API/compare/1.1.3...1.1.4) - 2025-08-18

- Add New Tool for Get Airflow Configs (airflow.cfg) ([af61503](https://github.com/call518/MCP-Airflow-API/commit/af61503ba45c80d26cb6a8730e9cbd7099a37603))
- UPDATE - Remove AIRFLOW\_\_WEBSERVER\_\_EXPOSE\_CONFIG environment variable from configuration files to streamline settings. Affected files: \`docker-compose.yml\`, \`mcp-config.json.stdio\`, \`mcp-server-docker-cmd.sh\`. Generated by Copilot. ([7af168b](https://github.com/call518/MCP-Airflow-API/commit/7af168ba52f6d4e569073218a14a2fa2c4f8a745))
- UPDATE - Enhance configuration management tools in \`README.md\`, \`docker-compose.yml\`, \`mcp-config.json.stdio\`, \`mcp-server-docker-cmd.sh\`, \`airflow\_api.py\`, and \`prompt\_template.md\` with new settings and detailed error handling. Generated by Copilot. ([af0b4f2](https://github.com/call518/MCP-Airflow-API/commit/af0b4f20b8ef99ec9ab0b2db6cfab1d6639ac836))
- UPDATE - Enhance configuration management functions in \`airflow\_api.py\` and \`prompt\_template.md\` with improved error handling and updated documentation. Generated by Copilot. ([a0fcede](https://github.com/call518/MCP-Airflow-API/commit/a0fcedefd0d476d8150adf62f8bcdbd7e62970e0))
- UPDATE - Add configuration management functions to \`airflow\_api.py\` and enhance documentation in \`prompt\_template.md\`. Generated by Copilot. ([67fa495](https://github.com/call518/MCP-Airflow-API/commit/67fa495041db8fd8f23fbc0c7ad285d16bcbb931))

## [1.1.3](https://github.com/call518/MCP-Airflow-API/compare/1.1.2...1.1.3) - 2025-08-18

- UPDATE - Enhance \`list\_connections\` function with advanced filtering and pagination support in \`airflow\_api.py\` and update documentation in \`prompt\_template.md\`. Generated by Copilot. ([524b9e1](https://github.com/call518/MCP-Airflow-API/commit/524b9e143d5c26a83793631bb431dcb28b2b8aef))

## [1.1.2](https://github.com/call518/MCP-Airflow-API/compare/1.1.1...1.1.2) - 2025-08-18

- UPDATE - Enhance documentation for DAG management functions in README.md. Generated by Copilot. ([41a30ac](https://github.com/call518/MCP-Airflow-API/commit/41a30acfe61c826aa8a55695199e83058a935abd))
- UPDATE - Add connection management functions and enhance documentation in \`airflow\_api.py\` and \`prompt\_template.md\`. Generated by Copilot. ([09d5df4](https://github.com/call518/MCP-Airflow-API/commit/09d5df4c82ce3f013f2632644d69bc956d353a10))

## [1.1.1](https://github.com/call518/MCP-Airflow-API/compare/1.1.0...1.1.1) - 2025-08-18

- Implement code changes to enhance functionality and improve performance ([146bf65](https://github.com/call518/MCP-Airflow-API/commit/146bf65259f3200a792ddadb64c981558ade4831))

## [1.1.0](https://github.com/call518/MCP-Airflow-API/compare/1.0.9...1.1.0) - 2025-08-18

- UPDATE - Refactor DAG-related functions for improved clarity and functionality in \`airflow\_api.py\` and \`functions.py\`. Generated by Copilot. ([29944e8](https://github.com/call518/MCP-Airflow-API/commit/29944e87f561532e9b26fcf44b49b98c1a1bfba0))
- UPDATE - Enhance \`get\_dags\_detailed\_batch\` documentation to include latest execution information and clarify output details in README.md and prompt\_template.md. Generated by Copilot. ([2e56f65](https://github.com/call518/MCP-Airflow-API/commit/2e56f6565cb74c30ba670c6eda1e69add6893241))
- Add New Tool - 'get\_dags\_detailed\_batch' ([21d10ff](https://github.com/call518/MCP-Airflow-API/commit/21d10ff67d9e5bd9b35bab6c0d9d68b7bb37d547))
- UPDATE - Revise README.md to enhance clarity and structure, adding key features and overview sections. Generated by Copilot. ([08cc2ac](https://github.com/call518/MCP-Airflow-API/commit/08cc2ac675ee1f3ae8f8caa777db8af486598bb9))
- UPDATE - Enhance README.md by adding a benefits section and improving formatting for clarity. Generated by Copilot. ([f3bc34d](https://github.com/call518/MCP-Airflow-API/commit/f3bc34d4dd24a1441217796f1aee11b771ee46b1))
- UPDATE - Clarify policy statement in README.md regarding language usage for LLM instructions. Generated by Copilot. ([80e7de5](https://github.com/call518/MCP-Airflow-API/commit/80e7de5e763d3fb8b1548e831b27adfff7c6baa3))

## [1.0.9](https://github.com/call518/MCP-Airflow-API/compare/1.0.8...1.0.9) - 2025-08-17

- UPDATE - Modify README.md and airflow\_api.py to reflect 'streamable-http' transport mode for MCP server. Generated by Copilot. ([7b7570c](https://github.com/call518/MCP-Airflow-API/commit/7b7570c97b7f141e328def392cde9e64f0208188))

## [1.0.8](https://github.com/call518/MCP-Airflow-API/compare/1.0.7...1.0.8) - 2025-08-17

- UPDATE/FIX - Enable 'streamable-http' transport for MCP server in airflow\_api.py. Generated by Copilot. ([3c910a8](https://github.com/call518/MCP-Airflow-API/commit/3c910a80fae44cc3a7c0b382bec64a9709b03f4b))
- UPDATE - Rearrange header in README.md for improved clarity. Generated by Copilot. ([13cd007](https://github.com/call518/MCP-Airflow-API/commit/13cd0075615576f71be96a2743a92b7b1adede3c))
- UPDATE - Remove 'reviewers' field from Dependabot configuration in dependabot.yml. Generated by Copilot. ([8f5aa67](https://github.com/call518/MCP-Airflow-API/commit/8f5aa679efea7204e8941557fd556c4b9f1a5cbd))
- UPDATE - Enhance Dependabot configuration for GitHub Actions and add scheduling details. Generated by Copilot. ([90c3fb3](https://github.com/call518/MCP-Airflow-API/commit/90c3fb3cb6ff992d0e015835e7d1643a71203252))

## [1.0.7](https://github.com/call518/MCP-Airflow-API/compare/1.0.6...1.0.7) - 2025-08-16

- UPDATE/FIX - Replcae 'streamable-http' with 'http' (Disable 'streamable-http') ([edf5f36](https://github.com/call518/MCP-Airflow-API/commit/edf5f368320aad37046a13fb10f2a1f1ccc843e3))
- Update AIRFLOW\_API\_PASSWORD in docker-compose.yml for security compliance. Generated by Copilot. ([7dd5c7d](https://github.com/call518/MCP-Airflow-API/commit/7dd5c7d9521738b6469ed7da6a897fe8158d7dca))

## [1.0.6](https://github.com/call518/MCP-Airflow-API/compare/1.0.5...1.0.6) - 2025-08-16

- Update AIRFLOW\_API\_PASSWORD in configuration files for consistency and security. Generated by Copilot. ([8688128](https://github.com/call518/MCP-Airflow-API/commit/86881280ad66622cdd214254fc6571df849b1e26))

## [1.0.5](https://github.com/call518/MCP-Airflow-API/compare/1.0.4...1.0.5) - 2025-08-16

- Update QuickStart section in README.md to clarify the use of OpenWebUI with MCP-Airflow-API. Generated by Copilot. ([9b248d7](https://github.com/call518/MCP-Airflow-API/commit/9b248d7edc17890e14b1f5937b9a075f5e9efdae))
- Update README.md to link to example queries and remove outdated DAG operation examples. Generated by Copilot. ([6f67cee](https://github.com/call518/MCP-Airflow-API/commit/6f67ceeaea0c8ebded9c706823fa6850acbb6316))

## [1.0.4](https://github.com/call518/MCP-Airflow-API/compare/1.0.3...1.0.4) - 2025-08-16

- Fix MCP\_SERVER\_PORT export order in mcp-server-docker-cmd.sh for correct environment variable setup. Generated by Copilot. ([ccfa7ca](https://github.com/call518/MCP-Airflow-API/commit/ccfa7ca9426fd1f93690249e6a3c6121e9505961))

## [1.0.3](https://github.com/call518/MCP-Airflow-API/compare/1.0.2...1.0.3) - 2025-08-16

- Add echo statement for building Docker image in MCP and MCPO scripts; remove trailing whitespace in mcp-server-docker-cmd.sh. Generated by Copilot. ([435692a](https://github.com/call518/MCP-Airflow-API/commit/435692abfc43ab564f2e3f69d47ed8842583a004))
- Refactor MCP server configuration to use stdio instead of http and remove MCP\_SERVER\_PORT references in smithery.yaml. Generated by Copilot. ([9188cf9](https://github.com/call518/MCP-Airflow-API/commit/9188cf930dcf6bf2c11e0f3c6bcefca236187eb6))
- Update MCP server port to 18000 in Dockerfile and smithery.yaml for consistency. Generated by Copilot. ([c86bc2e](https://github.com/call518/MCP-Airflow-API/commit/c86bc2e582535ce05c1ad6f0649b32dd77d7b007))

## [1.0.2](https://github.com/call518/MCP-Airflow-API/compare/1.0.1...1.0.2) - 2025-08-16

- Fix badge link in README.md for PyPI deployment workflow. Generated by Copilot. ([8d6b607](https://github.com/call518/MCP-Airflow-API/commit/8d6b60732169bcb7b5911fe45cb554dd3f396f47))

## [1.0.1](https://github.com/call518/MCP-Airflow-API/compare/1.0.0...1.0.1) - 2025-08-16

- Refactor Dockerfile and replace mcpo-proxy script with mcp-server script for improved MCP server execution. Generated by Copilot. ([54a4386](https://github.com/call518/MCP-Airflow-API/commit/54a438667e3048421b463d01aa34266ca969fd65))
- Update README.md to streamline documentation and clarify MCP server setup instructions. Generated by Copilot. ([860e568](https://github.com/call518/MCP-Airflow-API/commit/860e56899bf3f854d213548851d91ca6aa9c6493))

## [1.0.0](https://github.com/call518/MCP-Airflow-API/compare/0.6.0...1.0.0) - 2025-08-16

- \<Update\> Support 'stdio' + 'streamable-http' and Refactor Docker-Compose  Env. ([988429a](https://github.com/call518/MCP-Airflow-API/commit/988429af2a5db543d5f576e44022b60a2bf99e1e))

## [0.6.0](https://github.com/call518/MCP-Airflow-API/compare/0.5.9...0.6.0) - 2025-08-16

- Update mcpo-proxy image version to 1.0.1 in docker-compose.yml. Generated by Copilot. ([83f56cb](https://github.com/call518/MCP-Airflow-API/commit/83f56cb15351aca83fe4df879ca6bef637ec5e32))

## [0.5.9](https://github.com/call518/MCP-Airflow-API/compare/0.5.8...0.5.9) - 2025-08-16

- Enable MCP to run with stdio transport in airflow\_api.py. Generated by Copilot. ([7126066](https://github.com/call518/MCP-Airflow-API/commit/71260663d3d2fd5fc318380aac712b78a89d1fd8))

## [0.5.8](https://github.com/call518/MCP-Airflow-API/compare/0.5.7...0.5.8) - 2025-08-16

- Update Dockerfile and scripts for versioning and transport configuration. Generated by Copilot. - Updated Dockerfile to enable hot-reload in CMD. - Changed version tag from 1.0.0 to 1.0.1 in build script. - Commented out transport configurations in airflow\_api.py. ([d2faef3](https://github.com/call518/MCP-Airflow-API/commit/d2faef3a4120ea4fe96a567eb68a6f05fe7a2d5b))

## [0.5.7](https://github.com/call518/MCP-Airflow-API/compare/0.5.6...0.5.7) - 2025-08-16

- Remove Smithery badge and installation instructions from README.md to streamline documentation. Generated by Copilot. ([2ef2b40](https://github.com/call518/MCP-Airflow-API/commit/2ef2b4079d7d3b38085cc61dd59e42facf5377b7))

## [0.5.6](https://github.com/call518/MCP-Airflow-API/compare/0.5.5...0.5.6) - 2025-08-16

- Revert transport type changes in smithery.yaml and airflow\_api.py to stdio configuration. Generated by Copilot. ([6c4c5a2](https://github.com/call518/MCP-Airflow-API/commit/6c4c5a2e5b60b846104880d75c01ca378cddcd8e))

## [0.5.5](https://github.com/call518/MCP-Airflow-API/compare/0.5.4...0.5.5) - 2025-08-16

- Remove unused packages from uv.lock to streamline dependencies. Generated by Copilot. ([1f65f56](https://github.com/call518/MCP-Airflow-API/commit/1f65f5633bc356ff2a4c4d26784cfe74af7a2549))
- Remove CI workflow and related test files; update dependencies in pyproject.toml. Generated by Copilot. - Affected files: .github/workflows/ci.yml, tests/test\_diagnostics.py, tests/test\_prompt\_template.py, tests/utils.py, tests/config.py, tests/\_\_init\_\_.py, pyproject.toml. - Summary: Deleted CI workflow and various test files; updated dependencies in pyproject.toml. ([b740ec8](https://github.com/call518/MCP-Airflow-API/commit/b740ec866c07d1b4fb17111cf18a1be463a230c8))
- Refactor Dockerfile, pyproject.toml, smithery.yaml, airflow\_api.py, and uv.lock for HTTP transport support and dependency updates. Generated by Copilot. ([6c2bc91](https://github.com/call518/MCP-Airflow-API/commit/6c2bc916721ae7a7f8811728800fc2597c9b80b4))
- Revert "Enhance Dockerfile and configuration for HTTP transport support in MCP Airflow API. Generated by Copilot." ([acc47a5](https://github.com/call518/MCP-Airflow-API/commit/acc47a559a8117c18fcc96263a23b01587ed536e))
- Enhance Dockerfile and configuration for HTTP transport support in MCP Airflow API. Generated by Copilot. - Updated Dockerfile to include 'which' in base dependencies. - Changed start command type to 'http' in smithery.yaml. - Modified main function in airflow\_api.py to support HTTP transport based on PORT environment variable. ([63fba68](https://github.com/call518/MCP-Airflow-API/commit/63fba68728bde01f0edad8fb35d2fde35812de64))

## [0.5.4](https://github.com/call518/MCP-Airflow-API/compare/0.5.3...0.5.4) - 2025-08-16

- Revert "Enhance Dockerfile and Airflow API to support HTTP transport and improve error messages. Generated by Copilot." ([0762151](https://github.com/call518/MCP-Airflow-API/commit/0762151fd4141c291d68bf8a75e1b6abe1d14ab9))
- Enhance Dockerfile and Airflow API to support HTTP transport and improve error messages. Generated by Copilot. - Updated Dockerfile.smithery.ai to test binary accessibility and expose HTTP port. - Modified smithery.yaml to change start command type to HTTP. - Added transport and port arguments in airflow\_api.py for flexible server startup. - Improved error messages in functions.py for missing environment variables. ([ea38803](https://github.com/call518/MCP-Airflow-API/commit/ea38803a5a0a824388db95d3439de57507fb57f1))
- Fix newline issue at the end of README.md. Generated by Copilot. ([dd02ee7](https://github.com/call518/MCP-Airflow-API/commit/dd02ee77334f6943110a9b2386aa032514e3e36f))

## [0.5.3](https://github.com/call518/MCP-Airflow-API/compare/0.5.2...0.5.3) - 2025-08-16

- Remove curl command to fetch registry from Dockerfile.smithery.ai. Generated by Copilot. ([25dab37](https://github.com/call518/MCP-Airflow-API/commit/25dab3720741282d301b97dbfede6a9f33479cbc))
- Add curl command to fetch registry in Dockerfile.smithery.ai. Generated by Copilot. ([3732d41](https://github.com/call518/MCP-Airflow-API/commit/3732d41cadd6e640fa753cdcf125e241b1cc5a1b))
- Refactor Dockerfile.smithery.ai to ensure wheel is installed before other dependencies. Generated by Copilot. ([4a1cde9](https://github.com/call518/MCP-Airflow-API/commit/4a1cde977cb7b7a692578fd60539b83605e27774))
- Refactor Dockerfile.smithery.ai to remove unnecessary comments and streamline installation commands. Generated by Copilot. ([568b760](https://github.com/call518/MCP-Airflow-API/commit/568b760468210bab4ef2d8551d5ea7daf2432acf))
- Refactor Dockerfile.smithery.ai for improved structure and clarity. Generated by Copilot. ([d48b27a](https://github.com/call518/MCP-Airflow-API/commit/d48b27ad5a2599df37947e821f71c4449ab9036d))
- Add Dockerfile and smithery.yaml for MCP Airflow API setup. Generated by Copilot. ([cd94209](https://github.com/call518/MCP-Airflow-API/commit/cd94209c89f55a1ea93fdc0222f7246b2c2fc2ca))
- Remove Dockerfile.smithery.ai and smithery.yaml as part of project restructuring. Generated by Copilot. ([5dfc815](https://github.com/call518/MCP-Airflow-API/commit/5dfc8156025939bb41eda6740fddeb515b2f62de))
- Refactor pip install command in Dockerfile.smithery.ai to include no-cache-dir option for improved performance. Generated by Copilot. ([da333bc](https://github.com/call518/MCP-Airflow-API/commit/da333bccf86c313b60df546a33fd3242d5fb825e))
- Refactor smithery.yaml for improved clarity and consistency in configuration properties. Generated by Copilot. ([c363175](https://github.com/call518/MCP-Airflow-API/commit/c363175c96343f64c517bbea02c8ce75ddb5d014))
- Refactor smithery.yaml to remove unnecessary comments and improve clarity in configuration properties. Generated by Copilot. ([81f6ad5](https://github.com/call518/MCP-Airflow-API/commit/81f6ad590b649b8ccf628f574df4c42bed37786a))
- Remove waiting mechanism for pypi.org build completion from Dockerfile.smithery.ai. Generated by Copilot. ([163edeb](https://github.com/call518/MCP-Airflow-API/commit/163edeb55ddb1381dd8989e3532e2a82a576f4db))
- Update git tag fetching to store latest tag in a variable before updating version in pyproject.toml. Generated by Copilot. ([d45a2af](https://github.com/call518/MCP-Airflow-API/commit/d45a2af22f5ee7f946304dc95aee79d6e2739813))
- Refactor git tag fetching process in Dockerfile.smithery.ai for improved clarity and functionality. Generated by Copilot. ([c9e9875](https://github.com/call518/MCP-Airflow-API/commit/c9e987500c1ee47e8dfb549e379fe6012b4e092f))
- Refactor git tag fetching process in Dockerfile.smithery.ai for improved clarity and functionality. Generated by Copilot. ([78c38cb](https://github.com/call518/MCP-Airflow-API/commit/78c38cbe1aa6555e575662fc91e30c5727c75f19))
- Enhance debug information for git tags and update version in pyproject.toml. Generated by Copilot. ([bc4644c](https://github.com/call518/MCP-Airflow-API/commit/bc4644c43323a9f544c24901a486abe9ff0b1af6))
- Add waiting mechanism for pypi.org build completion in Dockerfile.smithery.ai. Generated by Copilot. ([df8866c](https://github.com/call518/MCP-Airflow-API/commit/df8866cd0d25eec5962fc6ada3eefceca4380ab7))
- Update version extraction command in Dockerfile.smithery.ai to ensure the latest tag is used in pyproject.toml. Generated by Copilot. ([ded5df3](https://github.com/call518/MCP-Airflow-API/commit/ded5df33c00bf0ca486a8db30bf611c624d9a1cf))
- Remove version update command from Dockerfile.smithery.ai. Generated by Copilot. ([a04454a](https://github.com/call518/MCP-Airflow-API/commit/a04454ac75650105b36604d56b72af7aeed5c67b))
- Update version extraction in Dockerfile.smithery.ai to use the latest tag directly. Generated by Copilot. ([46db751](https://github.com/call518/MCP-Airflow-API/commit/46db751cebc502c774a9f2e1119b2e9fb5a6a7bd))
- Refactor Dockerfile.smithery.ai to improve structure and clarity. Generated by Copilot. ([e4047bd](https://github.com/call518/MCP-Airflow-API/commit/e4047bd1ab8128347f681486ed9925b27986e17d))

## [0.5.2](https://github.com/call518/MCP-Airflow-API/compare/0.5.1...0.5.2) - 2025-08-15

- Remove testProfile section from smithery.yaml to streamline configuration. Generated by Copilot. ([e86cf5a](https://github.com/call518/MCP-Airflow-API/commit/e86cf5aff4e238628ff47722ce94f153aabff86b))
- Reintroduce waiting commands in Dockerfile.smithery.ai for build completion verification. Generated by Copilot. ([f531ea8](https://github.com/call518/MCP-Airflow-API/commit/f531ea83c58403fd8e04a80578e84b7d5b5c02a3))

## [0.5.1](https://github.com/call518/MCP-Airflow-API/compare/0.5.0...0.5.1) - 2025-08-15

- Fix formatting in smithery.yaml by removing trailing whitespace in testProfile section. Generated by Copilot. ([6415ffc](https://github.com/call518/MCP-Airflow-API/commit/6415ffcba1cf499fa11c10e30fb4e839566ffaf1))
- Add test profile configuration to smithery.yaml for pytest execution. Generated by Copilot. ([50fae02](https://github.com/call518/MCP-Airflow-API/commit/50fae027469c8cffefadbb855322567df7e5edbd))
- Update dependencies in Dockerfile.smithery.ai for improved compatibility and performance. Generated by Copilot. ([1a14a60](https://github.com/call518/MCP-Airflow-API/commit/1a14a6043307f40445bc72bfee635df55651c5ec))
- Implement code changes to enhance functionality and improve performance ([5cbe163](https://github.com/call518/MCP-Airflow-API/commit/5cbe1632cfdccb99f725f81d27bbb6265df63eb4))
- Remove unused UUID fetching and waiting commands from Dockerfile.smithery.ai. Generated by Copilot. ([87dfe3a](https://github.com/call518/MCP-Airflow-API/commit/87dfe3a36de5743c670bb71fbd727359ea26531c))

## [0.5.0](https://github.com/call518/MCP-Airflow-API/compare/0.4.9...0.5.0) - 2025-08-15

- Update README.md to enhance usage instructions and reorganize screenshots. Generated by Copilot. ([e2913ac](https://github.com/call518/MCP-Airflow-API/commit/e2913ac64c4b991ec11283d5d900e0801484c2dc))
- Update README.md to clarify usage instructions for mcp-config.json. Generated by Copilot. ([c2dfbd9](https://github.com/call518/MCP-Airflow-API/commit/c2dfbd95e35eb95f03309721255b7a4a33f56475))
- Add mcp-config.json section to README.md for usage clarification. Generated by Copilot. ([7dab5c7](https://github.com/call518/MCP-Airflow-API/commit/7dab5c72bb72eb9fbdda0df0b9b20a7a0e6ddcd0))

## [0.4.9](https://github.com/call518/MCP-Airflow-API/compare/0.4.8...0.4.9) - 2025-08-15

- Add usage example for MCP-Airflow-API in README.md for better clarity. Generated by Copilot. ([d7e3ecd](https://github.com/call518/MCP-Airflow-API/commit/d7e3ecd26078dc2acc0327ca2c6f3b5e84bb496e))
- Update README.md for improved clarity and structure in usage examples and setup instructions. Generated by Copilot. ([8e11dbd](https://github.com/call518/MCP-Airflow-API/commit/8e11dbd199cbc4a73724479100732b9045cf3ca3))

## [0.4.8](https://github.com/call518/MCP-Airflow-API/compare/0.4.7...0.4.8) - 2025-08-15

- Refactor code structure for improved readability and maintainability ([ff297a8](https://github.com/call518/MCP-Airflow-API/commit/ff297a820e7e007c4c5a16b07fc33891fa62c115))
- Update pause\_dag and unpause\_dag descriptions to include "in a table format" for clarity. Generated by Copilot. ([4d40e3a](https://github.com/call518/MCP-Airflow-API/commit/4d40e3a262077694d3d44cf568db496037122aa9))

## [0.4.7](https://github.com/call518/MCP-Airflow-API/compare/0.4.6...0.4.7) - 2025-08-15

- Remove \`list\_all\_dags\_paginated\` function and update documentation to use \`list\_dags(fetch\_all=True)\` instead. Generated by Copilot. ([6eed766](https://github.com/call518/MCP-Airflow-API/commit/6eed766d19778759d609aab990245e49efd13877))
- Add get\_dag function to retrieve detailed information for a specific DAG. Generated by Copilot. ([5496c10](https://github.com/call518/MCP-Airflow-API/commit/5496c103fa4bcaf468a0a190d1be91aaa3362f1a))
- Update example queries in README.md and prompt\_template.md to reflect accurate limits and filtering options for list\_dags function. Generated by Copilot. ([441d67d](https://github.com/call518/MCP-Airflow-API/commit/441d67def5541de30eb95767d91ecc1569b5d8c4))
- Update README.md and prompt\_template.md to change default limit in list\_dags examples from 100 to 10 for consistency. Generated by Copilot. ([b487165](https://github.com/call518/MCP-Airflow-API/commit/b487165ff94cd264df92b2723fb771da5b464ac7))

## [0.4.6](https://github.com/call518/MCP-Airflow-API/compare/0.4.5...0.4.6) - 2025-08-14

- Rename \`dag\_details\` function to \`get\_dag\` for consistency and clarity in the API. Updated references in documentation. Generated by Copilot. ([49aab55](https://github.com/call518/MCP-Airflow-API/commit/49aab5566b2a0d827ded5f4d0fee14f04c15f086))

## [0.4.5](https://github.com/call518/MCP-Airflow-API/compare/0.4.4...0.4.5) - 2025-08-14

- Enhance list\_dags function with optional filtering parameters for improved DAG retrieval. Generated by Copilot. - Updated airflow\_api.py to include id\_contains and name\_contains parameters. - Modified prompt\_template.md to reflect changes in function signature. ([8c54947](https://github.com/call518/MCP-Airflow-API/commit/8c5494744ad8b2f624b706162eb23d399f840ff6))

## [0.4.4](https://github.com/call518/MCP-Airflow-API/compare/0.4.3...0.4.4) - 2025-08-14

- Refactor code structure for improved readability and maintainability ([4f3c775](https://github.com/call518/MCP-Airflow-API/commit/4f3c7753b4d14b8572225071b105910b81c0f846))
- Update docker-compose.yml to change port mappings for open-webui and mcpo-proxy services. Generated by Copilot. ([521c60b](https://github.com/call518/MCP-Airflow-API/commit/521c60b421130c773f74bdff3f1fb95ea48f0696))
- Add verification badge to README.md for enhanced project credibility. Generated by Copilot. ([891eaf7](https://github.com/call518/MCP-Airflow-API/commit/891eaf7fd80708c645dd5d36c8fa2a37ec75affe))
- Add MSeeP.ai badge to README.md ([2d36d1b](https://github.com/call518/MCP-Airflow-API/commit/2d36d1bc5981d7b3439e4429e5579c1873f489c0))
- Remove outdated test coverage and structure sections from README.md for clarity. Generated by Copilot. ([4fd465b](https://github.com/call518/MCP-Airflow-API/commit/4fd465b5c74a6e58f8dbe465c5ef98acfebb4aa4))

## [0.4.3](https://github.com/call518/MCP-Airflow-API/compare/0.4.2...0.4.3) - 2025-08-14

- Update prompt\_template.md to renumber sections and improve organization of tool descriptions. Generated by Copilot. ([5f5ace9](https://github.com/call518/MCP-Airflow-API/commit/5f5ace9f8617f678cd0fddea8b42c2dc28db6f78))

## [0.4.2](https://github.com/call518/MCP-Airflow-API/compare/0.4.1...0.4.2) - 2025-08-14

- Update README.md and prompt\_template.md to clarify operational focus and guidelines for MCP server usage. Generated by Copilot. ([7c64a8e](https://github.com/call518/MCP-Airflow-API/commit/7c64a8e917bb883aa326c544b4fd5081ef7ceb13))

## [0.4.1](https://github.com/call518/MCP-Airflow-API/compare/0.4.0...0.4.1) - 2025-08-14

- Refactor date calculation context: Move \`get\_current\_time\_context\` to functions.py and update documentation for internal usage. Generated by Copilot. ([d262c38](https://github.com/call518/MCP-Airflow-API/commit/d262c38c6cdda0db8d11db1264d9bc76276e7439))

## [0.4.0](https://github.com/call518/MCP-Airflow-API/compare/0.3.9...0.4.0) - 2025-08-14

- Fix formatting in README.md for consistency. Generated by Copilot. ([e1769b1](https://github.com/call518/MCP-Airflow-API/commit/e1769b1ce39add74620232c9e84d9a771978a9b4))
- Update .gitignore to include additional VSCode and GitHub Copilot files. Generated by Copilot. ([6922505](https://github.com/call518/MCP-Airflow-API/commit/6922505c68f13ff9820fb48d53a31cb02a972145))
- Update .gitignore to include additional cache directories. Generated by Copilot. ([f420f86](https://github.com/call518/MCP-Airflow-API/commit/f420f86014d26ccc88d91c55fb7198d46aa02213))

## [0.3.9](https://github.com/call518/MCP-Airflow-API/compare/0.3.8...0.3.9) - 2025-08-13

- Update CI workflow permissions to ensure proper access for GitHub Actions. Generated by Copilot. ([35b9e62](https://github.com/call518/MCP-Airflow-API/commit/35b9e62ed46b7cb2534ddea2bc9ec6b2370c17b1))

## [0.3.8](https://github.com/call518/MCP-Airflow-API/compare/0.3.7...0.3.8) - 2025-08-13

- Fix CI: Update pyproject.toml to use hatchling build system ([d431cbb](https://github.com/call518/MCP-Airflow-API/commit/d431cbbfa7ad4034a73b5d06aed8ef46a681de2a))

## [0.3.7](https://github.com/call518/MCP-Airflow-API/compare/0.3.6...0.3.7) - 2025-08-13

- Add comprehensive testing framework and CI configuration for prompt template functionality ([8111a63](https://github.com/call518/MCP-Airflow-API/commit/8111a63677e0a8a0e0877884a174e4b96857af93))

## [0.3.6](https://github.com/call518/MCP-Airflow-API/compare/0.3.5...0.3.6) - 2025-08-13

- Optimize default limits and pagination for Airflow API functions to enhance performance and resource usage. Generated by Copilot. ([c849428](https://github.com/call518/MCP-Airflow-API/commit/c84942859497735bf93185a71bb5a8a9235a21ed))
- Enhance Airflow API session management with connection pooling and retry strategy. Generated by Copilot. ([70dc316](https://github.com/call518/MCP-Airflow-API/commit/70dc31655ddd5d93bfe13ca9fca9afdc2b9ebe28))

## [0.3.5](https://github.com/call518/MCP-Airflow-API/compare/0.3.4...0.3.5) - 2025-08-13

- Add date calculation verification steps and formatting rules to README for improved API usage guidance. Generated by Copilot. ([8862696](https://github.com/call518/MCP-Airflow-API/commit/8862696a1799ac5d1ad12011c1dca4eb1d101656))
- Enhance README and prompt template with large environment optimizations and improved default limits for API functions. Generated by Copilot. ([f683341](https://github.com/call518/MCP-Airflow-API/commit/f683341e48790db3ef7e505f603667b5ad735f8f))
- Enhance event log and import error tools with pagination support and increase default limits for better data retrieval. Generated by Copilot. ([823610a](https://github.com/call518/MCP-Airflow-API/commit/823610a4f5e046c0bc2c63d43939447e48ecb383))

## [0.3.4](https://github.com/call518/MCP-Airflow-API/compare/0.3.3...0.3.4) - 2025-08-13

- Enhance Airflow API with pagination support for DAG management and add comprehensive examples in documentation. Generated by Copilot. ([aa14069](https://github.com/call518/MCP-Airflow-API/commit/aa14069c9c279862080bd07c594aee62793ffc39))

## [0.3.3](https://github.com/call518/MCP-Airflow-API/compare/0.3.2...0.3.3) - 2025-08-13

- Add XCom management tools to Airflow API and update documentation. Generated by Copilot. - Affected files: README.md, airflow\_api.py, prompt\_template.md - Summary: Introduced \`list\_xcom\_entries\` and \`get\_xcom\_entry\` functions for managing XCom entries, and updated relevant documentation sections. ([1700a6a](https://github.com/call518/MCP-Airflow-API/commit/1700a6abba175ca18a513ca2f614f1a0cc4cc547))

## [0.3.2](https://github.com/call518/MCP-Airflow-API/compare/0.3.1...0.3.2) - 2025-08-13

- Add variable management tools to Airflow API and update documentation for clarity. Generated by Copilot. ([40fe506](https://github.com/call518/MCP-Airflow-API/commit/40fe5067c67280f5974b4e2d07cf31e4427f052d))

## [0.3.1](https://github.com/call518/MCP-Airflow-API/compare/0.3.0...0.3.1) - 2025-08-13

- Update README and airflow\_api.py to improve Airflow API documentation links and enhance DAG information returned. Generated by Copilot. ([9cc71f1](https://github.com/call518/MCP-Airflow-API/commit/9cc71f1c6b2a936420b60038f26173e57c65a2fe))

## [0.3.0](https://github.com/call518/MCP-Airflow-API/compare/0.2.9...0.3.0) - 2025-08-13

- Update README and airflow\_api.py to include Airflow API documentation link for better user reference. Generated by Copilot. ([edcd79d](https://github.com/call518/MCP-Airflow-API/commit/edcd79d5b2e6e60ca346862942379c0854f4541d))

## [0.2.9](https://github.com/call518/MCP-Airflow-API/compare/0.2.8...0.2.9) - 2025-08-13

- Bugfix - Date/Time Calcuration ([9848fee](https://github.com/call518/MCP-Airflow-API/commit/9848feeff783bcba65708f04bcf802bfecb60884))
- Add links to Issues and Smithery Deployment in README for improved navigation. Generated by Copilot. ([f1abe55](https://github.com/call518/MCP-Airflow-API/commit/f1abe5510220ed58e43786718b8f73e16e1d37dd))

## [0.2.8](https://github.com/call518/MCP-Airflow-API/compare/0.2.7...0.2.8) - 2025-08-12

- Enhance README and prompt template with new time context tool and example queries for improved user guidance. Generated by Copilot. ([ad45818](https://github.com/call518/MCP-Airflow-API/commit/ad458182abc8fb0a87d8ae63c7b98283e9c84dec))

## [0.2.7](https://github.com/call518/MCP-Airflow-API/compare/0.2.6...0.2.7) - 2025-08-12

- Update README and prompt template to include installation instructions via Smithery and enhance query examples for Airflow API tools. Generated by Copilot. ([8a1ad8a](https://github.com/call518/MCP-Airflow-API/commit/8a1ad8a4d67846583885a5a476a742638bf68a05))

## [0.2.6](https://github.com/call518/MCP-Airflow-API/compare/0.2.5...0.2.6) - 2025-08-12

- Add task instance management tools to Airflow API for enhanced functionality. Generated by Copilot. - Affected files: \`airflow\_api.py\`, \`prompt\_template.md\` - Summary: Introduced functions for listing, retrieving details, and managing task instances, including batch operations and log retrieval. ([4eb2e76](https://github.com/call518/MCP-Airflow-API/commit/4eb2e76a1d64c76068594812c68a8db6e2070c8a))
- Replace cachebust URL with UUID endpoint in Dockerfile for improved build process visibility. Generated by Copilot. ([e04ae79](https://github.com/call518/MCP-Airflow-API/commit/e04ae791d8d001f417154817ff0a3ca415b37190))
- Refactor Dockerfile to improve wait command visibility by adding a cachebust step. Generated by Copilot. ([173f125](https://github.com/call518/MCP-Airflow-API/commit/173f125d1bfb15232e040933d82e7ac89fd81f6f))

## [0.2.5](https://github.com/call518/MCP-Airflow-API/compare/0.2.4...0.2.5) - 2025-08-12

- Add pool management tools to Airflow API for listing and retrieving pool details. Generated by Copilot. ([8b70c78](https://github.com/call518/MCP-Airflow-API/commit/8b70c78c753f60daa797e7a6d7c9e632f961a9d4))
- Add health and version tools to Airflow API for improved cluster management. Generated by Copilot. ([a4cdee0](https://github.com/call518/MCP-Airflow-API/commit/a4cdee0cc5d8fadf2e0fc7136a37c38f77c4073e))
- Enhance Dockerfile wait command for better visibility during build process. Generated by Copilot. ([0bcb24d](https://github.com/call518/MCP-Airflow-API/commit/0bcb24df06b7dced31796699b388a24545ea7d33))
- Bugfix - Register All Tools ([77368be](https://github.com/call518/MCP-Airflow-API/commit/77368be324e74a3842518e244070bf9b8b6331a9))
- Add import error tools to Airflow API: list, retrieve, and summarize import errors. Generated by Copilot. ([9963941](https://github.com/call518/MCP-Airflow-API/commit/9963941c72b0b639be74052fc50fd9e87555d7e4))
- Add all\_dag\_event\_summary tool for event count summary of all DAGs in Airflow API ([b304673](https://github.com/call518/MCP-Airflow-API/commit/b30467353131552f28cc09c9be40b315d7eec696))
- Update dependencies for PyPI publishing workflow: enable build step and disable testpypi dependency. Generated by Copilot. ([041d878](https://github.com/call518/MCP-Airflow-API/commit/041d8786e4030d6027ad67186bc4a6ff69bc7dae))
- Refactor event log tools: rename and enhance functionality for better filtering and retrieval. Generated by Copilot. ([012c864](https://github.com/call518/MCP-Airflow-API/commit/012c8647c7e7a5572cf5a1fffed29932264fd691))
- Add list\_tasks tool to Airflow API for retrieving task details by DAG ID. Generated by Copilot. ([66c0222](https://github.com/call518/MCP-Airflow-API/commit/66c0222d4e3d63013b10933e1e4dd3ed4ed702d1))

## [0.2.4](https://github.com/call518/MCP-Airflow-API/compare/0.2.3...0.2.4) - 2025-08-12

- Reduce sleep duration in Dockerfile.smithery.ai from 300 to 120 seconds. Generated by Copilot. ([4edd442](https://github.com/call518/MCP-Airflow-API/commit/4edd4427c002a7d55cee142ddd0f94a01e91c077))

## [0.2.3](https://github.com/call518/MCP-Airflow-API/compare/0.2.2...0.2.3) - 2025-08-12

- Add sleep command to Dockerfile.smithery.ai for build delay. Generated by Copilot. ([9ffe0b2](https://github.com/call518/MCP-Airflow-API/commit/9ffe0b2207e4b6a4f096f43f1641958e4b4017a0))

## [0.2.2](https://github.com/call518/MCP-Airflow-API/compare/0.2.1...0.2.2) - 2025-08-12

- Refactor Dockerfile.smithery.ai: remove unnecessary app directory setup and configuration file copy. Generated by Copilot. ([379c8b2](https://github.com/call518/MCP-Airflow-API/commit/379c8b24d78e92ad93e88269973f9405751507db))

## [0.2.1](https://github.com/call518/MCP-Airflow-API/compare/0.2.0...0.2.1) - 2025-08-12

- Refactor Dockerfile structure: remove old Dockerfile.for-OpenWebUI-MCPO-Proxy and add new Dockerfile.OpenWebUI-MCPO-Proxy for improved build process. Generated by Copilot. ([5cd50c7](https://github.com/call518/MCP-Airflow-API/commit/5cd50c714c3cb5e502f3169a5a99ba4d19f9d5e7))

## [0.2.0](https://github.com/call518/MCP-Airflow-API/compare/0.1.9...0.2.0) - 2025-08-12

- Refactor Dockerfile structure: remove old Dockerfile and add new Dockerfile.smithery.ai for improved build process. Generated by Copilot. ([71345ea](https://github.com/call518/MCP-Airflow-API/commit/71345ead1eed8eb4ae36517d3b553254b35d4327))

## [0.1.9](https://github.com/call518/MCP-Airflow-API/compare/0.1.8...0.1.9) - 2025-08-12

- Add new DAG analysis and monitoring tools to enhance functionality. Generated by Copilot. - Affected files: src/mcp\_airflow\_api/airflow\_api.py, src/mcp\_airflow\_api/prompt\_template.md - Added functions for retrieving DAG details, task dependency graphs, source code, event logs, run durations, task durations, and calendar information. ([84fc486](https://github.com/call518/MCP-Airflow-API/commit/84fc486b76c9a6565760a4e332d8ff981edbee8f))

## [0.1.8](https://github.com/call518/MCP-Airflow-API/compare/0.1.7...0.1.8) - 2025-08-12

- Remove Smithery deployment step from pypi-publish.yml. Generated by Copilot. ([6f429db](https://github.com/call518/MCP-Airflow-API/commit/6f429db95dab6b0f060daba848dbf82070290c0f))

## [0.1.7](https://github.com/call518/MCP-Airflow-API/compare/0.1.6...0.1.7) - 2025-08-12

- Add deployment step to Smithery in pypi-publish.yml for automated releases. Generated by Copilot. ([b4cde1a](https://github.com/call518/MCP-Airflow-API/commit/b4cde1a8df8e371f9a279683fbf8f319e1b8fedc))

## [0.1.6](https://github.com/call518/MCP-Airflow-API/compare/0.1.5...0.1.6) - 2025-08-12

- Update mcp-airflow-api installation in Dockerfile to remove specific version constraint for flexibility. Generated by Copilot. ([ce47308](https://github.com/call518/MCP-Airflow-API/commit/ce47308abaa248ecd5da8d6755613d7c8d2955e3))
- Add 'set -euo pipefail' to run-mcp-inspector-local.sh for improved script robustness. Generated by Copilot. ([a87a426](https://github.com/call518/MCP-Airflow-API/commit/a87a4267c718098849547ace3844a68e7712d3e6))
- Update error handling in build-mcpo-server-docker-image.sh to use 'set -euo pipefail' for improved script robustness. Generated by Copilot. ([26b02c7](https://github.com/call518/MCP-Airflow-API/commit/26b02c7032eec0114abd361ca05c30828c9d4306))
- Fix script execution by changing 'set -o' to 'set -e' in build-mcpo-server-docker-image.sh. Generated by Copilot. ([d63f2b8](https://github.com/call518/MCP-Airflow-API/commit/d63f2b8607bdf08b147bf71ea71e22149e732875))
- Update mcp-airflow-api version in Dockerfile to ensure compatibility. Generated by Copilot. ([b6c02a6](https://github.com/call518/MCP-Airflow-API/commit/b6c02a60f839d16ba4b064b9721532a0785343c7))
- Update mcp-airflow-api version constraint in Dockerfile to remove specific version. Generated by Copilot. ([ebdc2da](https://github.com/call518/MCP-Airflow-API/commit/ebdc2da997394a1e8dd735aff231c63c2aec42bd))
- Update mcp-airflow-api version in Dockerfile to ensure compatibility. Generated by Copilot. ([e5e40e6](https://github.com/call518/MCP-Airflow-API/commit/e5e40e61166b096732f004d233bcc5c747f087ec))

## [0.1.5](https://github.com/call518/MCP-Airflow-API/compare/0.1.4...0.1.5) - 2025-08-12

- Enhance README.md with new MCP tools and prompt template details. Generated by Copilot. ([d4871b6](https://github.com/call518/MCP-Airflow-API/commit/d4871b6db736e295109fb78b8fff57358357316d))

## [0.1.4](https://github.com/call518/MCP-Airflow-API/compare/0.1.3...0.1.4) - 2025-08-12

- Add prompt template functionality and related utility functions for MCP API ([7e22eb4](https://github.com/call518/MCP-Airflow-API/commit/7e22eb4a8c3077e458cb80419747c8676b3ede6f))

## [0.1.3](https://github.com/call518/MCP-Airflow-API/compare/0.1.2...0.1.3) - 2025-08-12

- Update README.md to clarify the tested Airflow version format. Generated by Copilot. ([8c011fb](https://github.com/call518/MCP-Airflow-API/commit/8c011fb1241a1fb1632cebdd7cb9e89b0940a84c))
- Remove temporary swap file for MCP configuration. Generated by Copilot. ([f8e5aae](https://github.com/call518/MCP-Airflow-API/commit/f8e5aae8491ff3cf9ce40f052728b0a20c12dd5d))
- Update README.md to clarify the tested Airflow version with a version identifier. Generated by Copilot. ([469a42f](https://github.com/call518/MCP-Airflow-API/commit/469a42f7b72773dac1efd7a2f8f8e4417cd854f0))

## [0.1.2](https://github.com/call518/MCP-Airflow-API/compare/0.1.1...0.1.2) - 2025-08-12

- Update run-mcp-inspector-pypi.sh to change command execution from Python module to uvx for improved functionality. Generated by Copilot. ([61e5685](https://github.com/call518/MCP-Airflow-API/commit/61e568548b3a304bdec5187941ba1c79f0781d62))

## [0.1.1](https://github.com/call518/MCP-Airflow-API/compare/0.1.0...0.1.1) - 2025-08-11

- Add pause and unpause functionality for Airflow DAGs in airflow\_api.py. Generated by Copilot. ([99d56a4](https://github.com/call518/MCP-Airflow-API/commit/99d56a452fc5076215f45510aa7beb530fc5c819))
- Add roadmap section to README.md outlining future features and contributions. Generated by Copilot. ([ecf89f7](https://github.com/call518/MCP-Airflow-API/commit/ecf89f7a29d61c6552e8fe427d716ed081e2b6ad))

## [0.1.0](https://github.com/call518/MCP-Airflow-API/compare/0.0.9...0.1.0) - 2025-08-11

- Update README.md to add tested Airflow version for clarity. Generated by Copilot. ([1696b3a](https://github.com/call518/MCP-Airflow-API/commit/1696b3a3afa4e3caab120bb152c6b9c35680ccb9))

## [0.0.9](https://github.com/call518/MCP-Airflow-API/compare/0.0.8...0.0.9) - 2025-08-11

- Update smithery.yaml to change secret status of API credentials and log level to improve configuration clarity. Generated by Copilot. ([671decb](https://github.com/call518/MCP-Airflow-API/commit/671decb5b49ef545cfbc214409f3af04f15f649c))

## [0.0.8](https://github.com/call518/MCP-Airflow-API/compare/0.0.7...0.0.8) - 2025-08-11

- Refactor command arguments in configuration and script files to remove log level settings for cleaner execution. Affected files: mcp-config.json.local, mcp-config.json.pypi, run-mcp-inspector-local.sh, run-mcp-inspector-pypi.sh. Generated by Copilot. ([820ad38](https://github.com/call518/MCP-Airflow-API/commit/820ad382e74d96d7a33f34c108f169e6e2db341d))
- Refactor configuration files to include logging level settings for improved observability. Generated by Copilot. ([eec79fd](https://github.com/call518/MCP-Airflow-API/commit/eec79fdf771fd4611933073d4fd99c1c4256d46e))
- Rename section "Example Usage" to "Example Outputs" in README.md for clarity. Generated by Copilot. ([484ac55](https://github.com/call518/MCP-Airflow-API/commit/484ac55ef84870d53e0bd4f47c171add9d0e558e))
- Add README.md with project overview, features, usage instructions, and logging details. Generated by Copilot. ([72fd6d1](https://github.com/call518/MCP-Airflow-API/commit/72fd6d139f2b6a0a3b0b4618f82e4c0ceaaed939))

## [0.0.7](https://github.com/call518/MCP-Airflow-API/compare/0.0.6...0.0.7) - 2025-08-11

- Refactor and add new scripts for MCP Airflow API inspector; remove old script and add local and PyPI versions. Generated by Copilot. ([0b84ee1](https://github.com/call518/MCP-Airflow-API/commit/0b84ee1f20fda6b68604ea3c4146409b0fa42433))

## [0.0.6](https://github.com/call518/MCP-Airflow-API/compare/0.0.5...0.0.6) - 2025-08-11

- Refactor environment variable names for consistency; change 'AIRFLOW\_API\_USER' to 'AIRFLOW\_API\_USERNAME' in configuration files and scripts. Generated by Copilot. ([799b19a](https://github.com/call518/MCP-Airflow-API/commit/799b19a7028273e116e38ec072983a9c76f25bc4))

## [0.0.5](https://github.com/call518/MCP-Airflow-API/compare/0.0.4...0.0.5) - 2025-08-11

- Add Dockerfile for OpenWebUI MCPO Proxy and initialize MCP Airflow API package ([d2b0439](https://github.com/call518/MCP-Airflow-API/commit/d2b04390018fe0e61502ef780d0640cd2140be38))
- Update service names in configuration files for consistency; change 'ambar-api' to 'airflow-api' in mcp-config.json.local and mcp-config.json.pypi. Generated by Copilot. ([64155bd](https://github.com/call518/MCP-Airflow-API/commit/64155bd8ec09a714e6bdd7371e09e0892275563e))
- Update container names in docker-compose.yml for clarity and consistency; change 'open-webui' to 'mcp-airflow-api-open-webui' and 'mcpo-proxy' to 'mcp-airflow-api-mcpo-proxy'. Generated by Copilot. ([1c607f1](https://github.com/call518/MCP-Airflow-API/commit/1c607f1c7f284d9e1e80ec3c3152dff52f27d304))

## [0.0.4](https://github.com/call518/MCP-Airflow-API/compare/0.0.3...0.0.4) - 2025-08-11

- Update docker-compose and smithery configuration for MCP Airflow API; change ports and update environment variables ([8949c33](https://github.com/call518/MCP-Airflow-API/commit/8949c336621ca3e77b40c4d4497503faab4091d8))

## [0.0.3](https://github.com/call518/MCP-Airflow-API/compare/0.0.2...0.0.3) - 2025-08-11

- Remove unused configuration template and dotenv dependency; update environment variables in scripts and Dockerfiles ([80c3af2](https://github.com/call518/MCP-Airflow-API/commit/80c3af29f31a11ee429137b3b24b56014ac5d496))

## [0.0.2](https://github.com/call518/MCP-Airflow-API/compare/0.0.1...0.0.2) - 2025-08-11

- Add mcp-config.json.local and mcp-config.json.pypi for server configuration; update .gitignore to include mcp-config.json Generated by Copilot ([41118f6](https://github.com/call518/MCP-Airflow-API/commit/41118f6f59d62726b1a4aba4d71a995fc1054f4a))
- Update Airflow configuration and authentication; add Dependabot and PyPI workflows ([6547e07](https://github.com/call518/MCP-Airflow-API/commit/6547e071e17ba2ba0e9f9cb4e89be007d1bee585))

## [0.0.1](https://github.com/call518/MCP-Airflow-API/commits/0.0.1) - 2025-08-11

- Refactor code structure for improved readability and maintainability ([96a8f6d](https://github.com/call518/MCP-Airflow-API/commit/96a8f6d9749165589796de56f951d09024a316be))
- Add initial project files including .gitignore, .python-version, main.py, and pyproject.toml ([915a9d2](https://github.com/call518/MCP-Airflow-API/commit/915a9d2611c09742925d2a92110eca2f6aa08694))
- first commit ([81b8659](https://github.com/call518/MCP-Airflow-API/commit/81b8659e1c20480dda038cad0a9cc8b98c8ef9b4))
