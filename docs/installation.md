[← Back to the README](../README.md)

# 📦 Installation

## Requirements

| | |
| --- | --- |
| **Home Assistant** | 2026.10 or newer (OS, Supervised, Container or Core) |
| **Text-to-speech** | Any engine, e.g. Piper, Google Translate or Home Assistant Cloud. Without one, tones replace the announcements. |
| **OpenAI API key** | Only for the voice assistants. Create one at <https://platform.openai.com/api-keys>. |
| **Network** | The SIP port (UDP, default 5060) and the audio ports (UDP, default 10000–10100) must be reachable on the Home Assistant host. Run Docker containers with `network_mode: host`. |

> [!NOTE]
> The built-in **Voice over IP** integration also uses port 5060 by default. If you use it,
> pick another port for SIP Assistant, such as 5070. The setup detects ports that are in
> use.

## Marketplace (Home Assistant 2026.11 and newer)

Since Home Assistant 2026.11, HACS is built in as the **Marketplace**. SIP Assistant is not
in its catalog, so add it from its GitHub link:

1. Open **Settings → Marketplace**. The first time, read and accept the notice; until then
   the Marketplace does not install anything.
2. Choose **⋮ → Custom repositories → Add from link**, enter
   `https://github.com/Luisnator/HA_SIP_Service` and pick the type *Integration*. Adding a
   repository needs a GitHub connection; the Marketplace asks you to connect GitHub if it
   is not connected yet.
3. Open **SIP Assistant** in the Marketplace, install it and restart Home Assistant.

New versions show up as updates in the Marketplace. If you installed SIP Assistant through
HACS before, the Marketplace takes it over automatically when you update Home Assistant to
2026.11.

## HACS (Home Assistant 2026.10)

1. **HACS → ⋮ → Custom repositories**: add `https://github.com/Luisnator/HA_SIP_Service`
   with the type *Integration*.
2. Install **SIP Assistant** and restart Home Assistant.

## Manual

Download `sip_assistant.zip` from the
[latest release](https://github.com/Luisnator/HA_SIP_Service/releases/latest), extract it
into `<config>/custom_components/sip_assistant/` and restart Home Assistant.

## First setup

[![Add the SIP Assistant integration to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=sip_assistant)

Or go to **Settings → Devices & services → Add integration → SIP Assistant**.

1. **Phone connection**: the SIP port, the SIP user (e.g. `homeassistant`) and an optional
   password. With a password, phones have to sign in with digest authentication.
2. **Voice assistant**: optionally enter your OpenAI API key and pick the default model. You
   can add or change the key later in the panel.

The setup creates an assistant on key `0` that can control your home. Everything else is
set up in the **SIP Assistant** panel in the sidebar (administrators only). The
*Configure* button on the integration page opens it as well.

Next: [set up a phone](phones.md) and call your home.

## Updating

Install the update from the Marketplace (or HACS) and restart Home Assistant. Your
settings are carried over and migrated automatically when needed.
