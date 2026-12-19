[← Back to the README](../README.md)

# 🔢 Keypad commands

A keypad command gives an action a code. Callers dial the code and the command runs, with
a spoken confirmation if you like. Set them up on the **Keypad commands** tab.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/commands-dark.png">
  <img src="images/commands-light.png" alt="Keypad commands tab with the command Good night open in the editor">
</picture>

## What a command can do

| Type | What happens |
| --- | --- |
| **Run an entity** | Starts a script or scene, triggers an automation, presses a button or toggles a light, switch, fan, cover or input boolean |
| **Custom actions** | Runs any sequence built with Home Assistant's action editor. The variables `caller`, `caller_name` and `code` are available. |
| **Speak a text** | Reads out a template, e.g. `It is {{ states('sensor.outdoor_temperature') }} degrees outside.` |

## Codes

- 1–8 characters from `0`–`9` and `A`–`D`. `*` and `#` are reserved.
- A code that is not the beginning of another code runs right away. Otherwise SIP
  Assistant waits for more digits (3 seconds by default) or for `#`.
- Codes are shared with the [voice assistants](voice-assistants.md): every assistant also
  has a key.

## Options

| Option | Effect |
| --- | --- |
| **Spoken confirmation** | What callers hear after the command ran. Templates are supported. Empty: "*Name* has been executed". |
| **Mention in the menu announcement** | Lists the command in the menu that callers hear |
| **Assistants may run this command** | Voice assistants with *Run keypad commands* can run it when asked |
| **Description for the assistants** | Helps the assistants decide when to use the command |

> [!TIP]
> Commands that open doors or disarm alarms are best kept away from the assistants and
> protected by a [PIN](settings.md#call-flow).

## Create one

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/add-command-dark.gif">
  <img src="images/add-command-light.gif" alt="Creating the keypad command 5 that runs the script Open garage and confirms it out loud">
</picture>

Changes apply to the next call; running calls are not interrupted.

## Codes without a command

A code that has no command still fires the `sip_assistant_code_entered` event, so you can
handle it in an automation. See [automations](automations.md).
