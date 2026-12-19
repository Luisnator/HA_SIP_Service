[← Back to the README](../README.md)

# 🛠️ Development

## Backend

```bash
uv venv --python 3.14 .venv
uv pip install --python .venv/bin/python -r requirements_test.txt
.venv/bin/python -m pytest tests
.venv/bin/ruff check custom_components tests
```

## Panel

The panel is written in TypeScript with Lit and bundled into
`custom_components/sip_assistant/frontend/sip-assistant-panel.js`. The bundle is not
committed; build it when you run the integration from a source checkout:

```bash
cd frontend
npm ci
npm run typecheck
npm run build
```

## Releases

Bump `version` in `manifest.json` and publish a GitHub release with the matching tag (e.g.
`v0.4.0`). The *Release* workflow builds the panel and attaches the integration as
`sip_assistant.zip`, which the Marketplace (and HACS) installs.

## Code layout

| Path | Contents |
| --- | --- |
| `custom_components/sip_assistant/sip/` | SIP parser, SDP, digest authentication and the UDP server (transactions, dialogs, registrar) |
| `custom_components/sip_assistant/rtp/` | RTP packets, paced audio session, G.711, DTMF (RFC 4733 and INFO), tones |
| `custom_components/sip_assistant/call_session.py` | What happens during a call: greeting, PIN, keypad menu, assistants |
| `custom_components/sip_assistant/voice/` | GPT-Live and Realtime agents, Home Assistant tool bridge, web search, fast interruption |
| `custom_components/sip_assistant/websocket.py`, `panel.py` | Panel registration and its admin-only websocket API |
| `custom_components/sip_assistant/validation.py`, `defaults.py` | Validation shared by the config flow and the panel, defaults and migration |
| `frontend/` | Source of the configuration panel |
| `docs/` | This documentation and its images |
