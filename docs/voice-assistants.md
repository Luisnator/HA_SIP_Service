[← Back to the README](../README.md)

# 🗣️ Voice assistants

Voice assistants let callers simply say what they want: "Turn on the kitchen lights",
"Is the garage door closed?" or "What's the weather tomorrow?". They run on OpenAI's voice
models and use Home Assistant's own tools to act in your home. Set them up on the
**Assistants** tab; an [OpenAI API key](settings.md#connection) is required.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/assistants-dark.png">
  <img src="images/assistants-light.png" alt="Assistants tab with the assistant Home open in the editor">
</picture>

## One key per assistant

Every assistant answers on its own key, so you can offer different assistants for different
purposes:

| Key | Assistant | Control devices | Keypad commands | Web search |
| --- | --- | :---: | :---: | :---: |
| `0` | Home | ✅ | ✅ | ❌ |
| `8` | Research | ❌ | ❌ | ✅ |

Callers press the key in the menu, or the call starts with an assistant right away (see
[call flow](settings.md#call-flow)).

## Models

| | GPT-Live | Realtime API |
| --- | --- | --- |
| **How it works** | A full-duplex voice model talks to the caller and hands tool use to a fast backend model | One speech-to-speech model talks and uses the tools itself |
| **Strengths** | The most natural conversations | One model for everything, fewer settings |
| **Default model** | GPT-Live 1.2 | `gpt-realtime-2.1` |

Assistants still on the deprecated `gpt-live-1` are moved to GPT-Live 1.2 automatically.
The model fields also accept names that are not in the list.

**Advanced model settings**

- **Backend model** and **reasoning effort** (GPT-Live): the model that runs tools and web
  searches. Lower effort answers faster.
- **Speech eagerness** (GPT-Live): how readily the assistant answers when the caller
  pauses. *Low* gives callers more time, for example to read out numbers; *high* suits
  short yes/no answers. *Medium* is OpenAI's default.

## Voice and instructions

- **Voice**: pick one from the list; GPT-Live also offers more voices that can be typed in
  by name.
- **Instructions**: personality and behaviour. Templates are supported, with the variables
  `caller` and `caller_name`, e.g. `The caller is {{ caller_name }}.`

## Access and tools

| Option | What the assistant can do |
| --- | --- |
| **Control devices** | Switch and query entities through the selected Home Assistant APIs. *Device control* (called *Assist* before Home Assistant 2026.11) only sees entities exposed to Assist. APIs that need an administrator, such as *Home Assistant* for managing automations, are not offered: a call has no signed-in user. |
| **Run keypad commands** | Run the [keypad commands](keypad-commands.md) that allow it |
| **Web search** | Look up current information such as news, weather or opening hours. GPT-Live uses OpenAI's hosted web search in its backend; the Realtime API calls a web search function that uses the Responses API. |

> [!WARNING]
> Web pages can contain hidden instructions (prompt injection) that try to make the
> assistant act in your home. The panel warns you if an assistant combines web search with
> device control or keypad commands.

## Conversation

| Option | Default | Effect |
| --- | :---: | --- |
| **Greet the caller** | on | The assistant speaks first, in the language of its instructions. *Opening words* set exactly what it says, in any language (templates are supported). When off, it listens and answers whatever the caller says first. |
| **Fast interruption** | on | SIP Assistant notices the caller talking over the assistant on the phone line and stops playback at once, instead of waiting for OpenAI's turn detection. Turn it off if background noise cuts the assistant off. |
| **Finish requests after hanging up** | on | If the caller hangs up right after asking for something ("add milk to the shopping list"), the assistant stays connected for up to 15 seconds to carry it out. |

Nothing the caller says is lost while the assistant connects: up to five seconds of audio
are buffered and sent once the session is ready. If the caller starts talking before the
assistant is connected, it answers that instead of greeting.
