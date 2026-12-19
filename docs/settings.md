[← Back to the README](../README.md)

# ⚙️ Call flow and connection

<table>
  <tr>
    <td width="50%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="images/call-flow-dark.png">
        <img src="images/call-flow-light.png" alt="Call flow tab">
      </picture>
    </td>
    <td width="50%">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="images/connection-dark.png">
        <img src="images/connection-light.png" alt="Connection tab">
      </picture>
    </td>
  </tr>
</table>

## Call flow

What callers hear and how the keypad menu behaves. Changes apply to the next call.

| Setting | Default | Effect |
| --- | :---: | --- |
| **When a call is answered, start with** | Keypad menu | The keypad menu, or one of the [assistants](voice-assistants.md) right away |
| **Greeting** | "Hello, this is Home Assistant." | Spoken first. Templates with `caller` and `caller_name` are supported. Empty: no greeting. |
| **Announce the menu** | on | Reads out all commands and assistants. When off, a short tone signals that input is expected. |
| **Custom menu announcement** | – | Replaces the generated announcement. Templates are supported. |
| **PIN** | – | 4–12 digits that callers enter, followed by `#`, before anything else |
| **Text-to-speech engine** | preferred engine | Speaks the greeting, menu and confirmations |
| **Language** | Home Assistant's | Language of announcements and assistants |
| **Wait for further digits** | 3 s | How long to wait before a multi-digit code is submitted. `#` submits right away. |
| **Maximum call duration** | 15 min | Calls end automatically after this time |
| **Ignore handset noise** | 300 ms | Assistants ignore the caller's audio for this long after answering, so lifting the handset is not taken as speech. Useful for phones that dial when picked up. `0`: off. |

## Connection

Changes to the SIP connection or the network settings restart the SIP server and end
running calls.

**SIP connection**

| Setting | Default | Effect |
| --- | :---: | --- |
| **SIP port (UDP)** | 5060 | The port phones call. The *Voice over IP* integration also uses 5060. |
| **SIP user** | `homeassistant` | User part of the SIP address and username for authentication |
| **Password** | – | With a password, phones have to sign in with digest authentication |

**OpenAI**

The API key is used by all assistants. Without one, the assistants cannot be reached. Create
a key at <https://platform.openai.com/api-keys>.

**Network and security**

| Setting | Default | Effect |
| --- | :---: | --- |
| **Allowed networks** | private networks | Networks (CIDR, comma separated) that may call. Empty allows everyone. |
| **First and last RTP port** | 10000–10100 | UDP ports for the call audio, one per call |
| **Advertised address** | – | Only needed behind NAT: the address placed in the SIP and SDP headers |
| **Simultaneous calls** | 2 | Further calls are turned away as busy |
