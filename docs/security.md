[← Back to the README](../README.md)

# 🔐 Security and privacy

## Who can call

- By default only private networks may call. Change this under
  [Connection → Allowed networks](settings.md#connection).
- Do **not** forward the SIP port to the internet. SIP Assistant has no encryption (SRTP);
  call from outside through a VPN.
- Set a SIP password and/or a PIN, especially when commands control doors or alarms.
- The maximum call duration ends every call after the configured time (15 minutes by
  default).

## What the assistants can do

- Assistants only control devices when *Control devices* is enabled, and then only the
  entities exposed to Assist (*Settings → Voice assistants → Expose*).
- They only run the keypad commands that allow it.
- APIs that need an administrator are never offered on the phone.
- The panel warns when an assistant combines web search with access to your home, because
  web pages can contain hidden instructions (prompt injection).

## What goes to OpenAI

Audio is sent to OpenAI only while a caller talks to an assistant, never in the keypad
menu. Keypad commands and the menu don't use OpenAI at all; announcements are spoken by the
text-to-speech engine you choose.

The panel and its settings are available to administrators only. The diagnostics download
leaves out passwords and API keys.
