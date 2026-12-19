[← Back to the README](../README.md)

# 🤖 Automations

## Entities

| Entity | Shows |
| --- | --- |
| **Call state** (`sensor.sip_assistant_call_state`) | `idle`, `pin`, `menu` or `assistant`. Attributes: `active_calls` and, during a call, `caller`, `caller_name` and `call_started`. |
| **Last caller** (`sensor.sip_assistant_last_caller`) | Name and number of the last caller. Attributes: `number`, `name`, `uri`, `address`. |
| **Last call** (`sensor.sip_assistant_last_call`) | When the last call started |
| **SIP address** (`sensor.sip_assistant_sip_address`) | The address phones dial |
| **Call** (`event.sip_assistant_call`) | Every call event listed below |
| **Hang up** (`button.sip_assistant_hang_up`) | Ends all running calls |

## Events

Every event is shown on the **Call** event entity and fired on the event bus as
`sip_assistant_<type>`:

| Event | Data |
| --- | --- |
| `call_started`, `call_ended` | `caller`, `caller_name`, `caller_address`, `call_id`; when a call ends also `reason` and `duration` |
| `code_entered` | `code`, `command` (`null` for codes without a command) |
| `command_executed` | `code`, `command`, `success` |
| `assistant_started` | caller data, `assistant`, `assistant_id` |
| `pin_failed`, `call_rejected` | caller data or `reason` |

## Examples

**React to a code that has no keypad command**

```yaml
triggers:
  - trigger: event
    event_type: sip_assistant_code_entered
    event_data:
      code: "4711"
actions:
  - action: lock.unlock
    target:
      entity_id: lock.front_door
```

**Get a notification when someone calls**

```yaml
triggers:
  - trigger: event
    event_type: sip_assistant_call_started
actions:
  - action: notify.notify
    data:
      message: "{{ trigger.event.data.caller_name or trigger.event.data.caller }} is calling Home Assistant"
```
