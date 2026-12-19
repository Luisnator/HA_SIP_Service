![SIP Assistant: call your Home Assistant](docs/images/banner.png)

<p align="center">
  <a href="https://github.com/Luisnator/HA_SIP_Service/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/Luisnator/HA_SIP_Service?style=flat-square&color=03a9f4"></a>
  <img alt="Home Assistant 2026.10 or newer" src="https://img.shields.io/badge/Home%20Assistant-2026.10%2B-41BDF5?style=flat-square&logo=homeassistant&logoColor=white">
  <a href="https://github.com/Luisnator/HA_SIP_Service/actions/workflows/validate.yml"><img alt="Validate" src="https://img.shields.io/github/actions/workflow/status/Luisnator/HA_SIP_Service/validate.yml?branch=main&style=flat-square&label=validate"></a>
  <a href="https://github.com/Luisnator/HA_SIP_Service/blob/main/LICENSE"><img alt="MIT License" src="https://img.shields.io/github/license/Luisnator/HA_SIP_Service?style=flat-square"></a>
</p>

<p align="center">
  <b>Pick up a phone and talk to your home.</b><br>
  Press a key to run a scene, or ask an AI voice assistant to do it for you.<br>
  Works with any SIP phone, called directly by IP: no phone provider, no PBX.
</p>

<p align="center">
  <a href="#-quick-start"><b>Quick start</b></a> ·
  <a href="#-features">Features</a> ·
  <a href="#%EF%B8%8F-the-panel">The panel</a> ·
  <a href="#-documentation">Documentation</a>
</p>

![A call: the caller hears the menu, presses 1 to switch off the lights and lock the door, then presses 0 and asks the voice assistant to turn the kitchen lights back on](docs/images/how-it-works.gif)

## ✨ Features

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🔢 Keypad commands</h3>
      Give a script, scene, automation or light a code. Callers dial it and it runs, with a spoken confirmation. Commands can also run custom actions or read out a sensor value.
    </td>
    <td width="33%" valign="top">
      <h3>🗣️ Voice assistants</h3>
      Talk to OpenAI's GPT-Live or the Realtime API. Each assistant has its own key, voice, instructions and permissions: control devices, run keypad commands, search the web.
    </td>
    <td width="33%" valign="top">
      <h3>🖥️ Its own panel</h3>
      Set everything up in the sidebar with Home Assistant's own pickers and editors. Live call status and setup checks show what needs attention.
    </td>
  </tr>
</table>

- 📞 **Direct calls by IP** from softphones, SIP desk phones and analog telephone adapters
- ⚡ **Natural conversations**: the assistant stops as soon as you talk over it, hears you
  from the first word and still finishes a request when you hang up right after it
- 🔐 **Safe by default**: only your local network may call; add a SIP password, a PIN and a
  maximum call duration
- 📊 **Ready for automations**: entities for the call state and the last caller, an event
  for every step of a call and a button to hang up
- 🌍 **English and German**, spoken by the text-to-speech engine of your choice

## 🖥️ The panel

![Overview tab: call status during a call, SIP address, setup checks and the keypad layout](docs/images/overview-dark.png)

<table>
<tr>
<td width="50%">

![Keypad commands tab with the command editor](docs/images/commands-dark.png)

</td>
<td width="50%">

![Assistants tab with the editor of a voice assistant](docs/images/assistants-dark.png)

</td>
</tr>
<tr>
<td align="center"><b>Keypad commands</b>: what each code does</td>
<td align="center"><b>Assistants</b>: model, voice, instructions, permissions</td>
</tr>
</table>

<details>
<summary><b>Watch: a new keypad command in 20 seconds</b></summary>

![Creating the keypad command 5 that runs the script Open garage and confirms it out loud](docs/images/add-command-dark.gif)

</details>

## 🚀 Quick start

1. **Install** SIP Assistant from the Marketplace (formerly HACS): add
   `https://github.com/Luisnator/HA_SIP_Service` as a custom repository of type
   *Integration*, install it and restart Home Assistant.
   [Other ways to install →](docs/installation.md)
2. **Add the integration** and optionally enter your OpenAI API key:

   [![Add the SIP Assistant integration to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=sip_assistant)

3. **Call** `sip:homeassistant@<home-assistant-ip>` from a softphone such as Linphone or
   MicroSIP. With an API key, press `0` to talk to the voice assistant that was set up for
   you.
   [Phone setup →](docs/phones.md)

Then open **SIP Assistant** in the sidebar to add keypad commands and assistants.

<details>
<summary><b>Requirements</b></summary>

- Home Assistant **2026.10** or newer (OS, Supervised, Container or Core)
- A text-to-speech engine for announcements, e.g. Piper, Google Translate or Home Assistant
  Cloud. Without one, tones are played instead.
- An [OpenAI API key](https://platform.openai.com/api-keys), only for the voice assistants
- The SIP port (UDP, default 5060) and the audio ports (UDP, default 10000–10100) must be
  reachable on the Home Assistant host. Run Docker containers with `network_mode: host`.

The built-in *Voice over IP* integration also uses port 5060. If you use it, pick another
port for SIP Assistant, such as 5070.

</details>

## 📚 Documentation

| | Guide | What's inside |
| --- | --- | --- |
| 📦 | [Installation](docs/installation.md) | Marketplace, HACS or manual install, first setup, updates |
| ☎️ | [Phones and calling](docs/phones.md) | What callers hear, softphone and desk phone setup, codecs |
| 🔢 | [Keypad commands](docs/keypad-commands.md) | Command types, codes, spoken confirmations, templates |
| 🗣️ | [Voice assistants](docs/voice-assistants.md) | GPT-Live and Realtime API, voices, permissions, all options |
| ⚙️ | [Call flow and connection](docs/settings.md) | Greeting, PIN, menu, timeouts, SIP and network settings |
| 🤖 | [Automations](docs/automations.md) | Entities, events and examples |
| 🔐 | [Security and privacy](docs/security.md) | What is protected, what goes to OpenAI |
| 🩺 | [Troubleshooting](docs/troubleshooting.md) | Audio, keys, interruptions, logs and diagnostics |
| 🛠️ | [Development](docs/development.md) | Tests, building the panel, releases, code layout |

## 📄 License

SIP Assistant is released under the [MIT License](LICENSE).
