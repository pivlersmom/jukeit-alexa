"""Einrichtung: ein Klick, wenn JUKEIT als Add-on läuft."""
from __future__ import annotations

from typing import Any

import aiohttp
import voluptuous as vol

from homeassistant.components import webhook
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_WEBHOOK_ID
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import CONF_ADDON, DEFAULT_ADDON, DOMAIN


class JukeitAlexaFlow(ConfigFlow, domain=DOMAIN):
    """Adresse des Add-ons prüfen und speichern."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        url = DEFAULT_ADDON
        if user_input is not None:
            url = user_input[CONF_ADDON].strip().rstrip("/")
            try:
                async with async_get_clientsession(self.hass).get(f"{url}/party/alexa/hello", timeout=aiohttp.ClientTimeout(total=8)) as resp:
                    ok = resp.status == 200 and (await resp.json()).get("app") == "jukeit"
                    if resp.status == 404:
                        errors["base"] = "too_old"
                    elif not ok:
                        errors["base"] = "cannot_connect"
            except (aiohttp.ClientError, TimeoutError, ValueError):
                errors["base"] = "cannot_connect"
            if not errors:
                return self.async_create_entry(title="JUKEIT Alexa", data={CONF_ADDON: url, CONF_WEBHOOK_ID: webhook.async_generate_id()})
        return self.async_show_form(step_id="user", data_schema=vol.Schema({vol.Required(CONF_ADDON, default=url): str}), errors=errors)
