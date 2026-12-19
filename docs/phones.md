[← Back to the README](../README.md)

# ☎️ Phones and calling

SIP Assistant is a SIP server inside Home Assistant. Phones call it directly by its IP
address; there is no phone provider and no PBX in between. The address to dial is shown on
the **Overview** tab of the panel, for example `sip:homeassistant@192.168.1.20`.

## What callers hear

1. **Greeting**, then the **PIN** if one is set (finish it with `#`)
2. **Menu announcement** that lists the commands and assistants; any key interrupts it
3. **A code**: unique codes run right away, others after the digit timeout or `#`
4. **An assistant's key** connects you to that assistant
5. In a conversation, `*` returns to the menu; saying goodbye ends the call

Calls can also start directly with an assistant instead of the menu (see
[call flow](settings.md#call-flow)).

| Key | Meaning |
| --- | --- |
| `0`–`9`, `A`–`D` | Keypad codes and assistant keys |
| `*` | Repeat the menu, or return to it from a conversation |
| `#` | Finish a multi-digit code or the PIN |

## Softphones

| App | Setup |
| --- | --- |
| **Linphone, MicroSIP** | Dial `sip:homeassistant@<home-assistant-ip>` without an account. Append the port if it is not 5060, e.g. `:5070`. |
| **Apps that need an account (e.g. Zoiper), or with a SIP password** | Create a SIP account with the SIP user as username and `<home-assistant-ip>:<port>` as domain or server, over UDP. SIP Assistant accepts the registration; then call the SIP user. |

## Desk phones and analog adapters

Most SIP desk phones and analog telephone adapters can call a SIP address or an IP address
directly (often called *direct IP call* or *IP dialing*). Put the SIP address on a speed
dial or function key, or let the phone dial it when the handset is lifted (*hotline*). For
phones that dial as soon as they are picked up, the call flow setting
[*Ignore handset noise*](settings.md#call-flow) keeps the rattle of the handset from being
taken as speech.

## Codecs and keys

- **Audio**: G.711 A-law (PCMA) and µ-law (PCMU)
- **Keys (DTMF)**: RFC 4733 (often labelled "RFC 2833") or SIP INFO. In-band DTMF is not
  recognised.
- **Encryption**: SRTP is not supported. To call from outside your home, connect through a
  VPN instead of forwarding the SIP port.
