[← Back to the README](../README.md)

# 🩺 Troubleshooting

Start with the **Overview** tab of the panel: its checks point out a missing API key, a
missing text-to-speech engine or risky assistant settings.

| Problem | What to do |
| --- | --- |
| **No audio or one-way audio** | Open the RTP port range (UDP) in your firewall, use `network_mode: host` with Docker and set the [advertised address](settings.md#connection) behind NAT. |
| **Keys are not recognised** | Set the phone's DTMF mode to "RFC 2833/4733" or "SIP INFO". In-band DTMF is not evaluated. |
| **The call is rejected** | Check the [allowed networks](settings.md#connection), the SIP password and the number of simultaneous calls. Turned-away calls fire the `sip_assistant_call_rejected` event with the reason. |
| **The assistant cuts itself off** | Turn off *Fast interruption* for that assistant. |
| **The assistant reacts to the handset being picked up** | Raise *Ignore handset noise* in the [call flow](settings.md#call-flow). |
| **The assistant answers too early or too late** | Change its *Speech eagerness* (GPT-Live, advanced settings). |
| **Setup fails because the port is in use** | Choose another SIP port, e.g. when the Voice over IP integration is active. |
| **Announcements are only tones** | Install a text-to-speech engine or pick one in the [call flow](settings.md#call-flow). |

## Logs

```yaml
logger:
  logs:
    custom_components.sip_assistant: debug
```

## Diagnostics

On the integration page, **⋮ → Download diagnostics** gives you the settings (without
passwords or keys) and the active calls. Attach it when you
[open an issue](https://github.com/Luisnator/HA_SIP_Service/issues).
