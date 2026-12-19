"""The SIP Assistant integration: call Home Assistant over SIP."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EVENT_HOMEASSISTANT_STOP, Platform
from homeassistant.core import Event, HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType

from . import websocket
from .const import CONFIG_MINOR_VERSION, CONFIG_VERSION, DOMAIN, LOGGER
from .defaults import migrate_retired_live_models, migrate_v1_options
from .gateway import SipAssistantGateway
from .panel import async_register_panel, async_unregister_panel
from .settings import Settings

PLATFORMS: list[Platform] = [Platform.BUTTON, Platform.EVENT, Platform.SENSOR]
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

type SipAssistantConfigEntry = ConfigEntry[SipAssistantGateway]


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up the integration."""
    websocket.async_setup(hass)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: SipAssistantConfigEntry) -> bool:
    """Set up SIP Assistant from a config entry."""
    settings = Settings.from_entry(hass, entry)
    gateway = SipAssistantGateway(hass, entry, settings)
    try:
        await gateway.async_start()
    except OSError as err:
        raise ConfigEntryNotReady(
            translation_domain=DOMAIN,
            translation_key="port_unavailable",
            translation_placeholders={"port": str(settings.sip_port), "error": str(err)},
        ) from err

    entry.runtime_data = gateway

    async def _async_stop(event: Event) -> None:
        await gateway.async_stop()

    entry.async_on_unload(hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, _async_stop))
    entry.async_on_unload(entry.add_update_listener(_async_update_listener))
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    await async_register_panel(hass)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: SipAssistantConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        await entry.runtime_data.async_stop()
        if not any(
            other.entry_id != entry.entry_id
            for other in hass.config_entries.async_loaded_entries(DOMAIN)
        ):
            async_unregister_panel(hass)
    return unload_ok


async def async_migrate_entry(hass: HomeAssistant, entry: SipAssistantConfigEntry) -> bool:
    """Migrate older config entries."""
    if entry.version > CONFIG_VERSION:
        return False
    if entry.version == 1:
        options = migrate_v1_options(hass, entry)
        for subentry_id in list(entry.subentries):
            hass.config_entries.async_remove_subentry(entry, subentry_id)
        hass.config_entries.async_update_entry(
            entry, options=options, version=CONFIG_VERSION, minor_version=1
        )
        LOGGER.info("Migrated SIP Assistant entry %s to version %s", entry.title, CONFIG_VERSION)
    if entry.version == CONFIG_VERSION and entry.minor_version < CONFIG_MINOR_VERSION:
        hass.config_entries.async_update_entry(
            entry,
            options=migrate_retired_live_models(entry.options),
            minor_version=CONFIG_MINOR_VERSION,
        )
        LOGGER.info("Moved SIP Assistant entry %s off retired GPT-Live models", entry.title)
    return True


async def _async_update_listener(hass: HomeAssistant, entry: SipAssistantConfigEntry) -> None:
    """Apply changed options and commands, restarting the server only if needed."""
    gateway = entry.runtime_data
    settings = Settings.from_entry(hass, entry)
    if settings.sip_server_config() != gateway.settings.sip_server_config():
        LOGGER.debug("SIP settings changed, reloading")
        hass.config_entries.async_schedule_reload(entry.entry_id)
        return
    gateway.async_update_settings(settings)
