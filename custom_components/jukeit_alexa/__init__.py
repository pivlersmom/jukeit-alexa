"""JUKEIT Alexa: reicht Anfragen des Alexa-Skills an das Add-on JUKEIT weiter.

Lernkarte: Amazon braucht eine Adresse im Internet mit gültigem Zertifikat. Home Assistant hat die schon – über Nabu Casa oder eine
eigene Domain. Diese Erweiterung legt dort einen Webhook mit einer geheimen, zufälligen Adresse an und gibt jede Anfrage unverändert an
JUKEIT weiter. Ob sie wirklich von Amazon kommt, prüft JUKEIT an der Unterschrift. Mehr macht die Erweiterung nicht.
"""
from __future__ import annotations

import asyncio
import logging

import aiohttp
from aiohttp import web

from homeassistant.components import webhook
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_WEBHOOK_ID
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.network import NoURLAvailableError

from .const import CONF_ADDON, DOMAIN

_LOGGER = logging.getLogger(__name__)
HEADERS = ("Signature", "Signature-256", "SignatureCertChainUrl", "Content-Type")
MAX_BODY = 200_000


async def _public_url(hass: HomeAssistant, webhook_id: str) -> str:
    """Adresse für Amazon: Nabu Casa, sonst die eigene https-Adresse. Leer, wenn es keine gibt."""
    if "cloud" in hass.config.components:
        from homeassistant.components import cloud  # noqa: PLC0415

        if cloud.async_active_subscription(hass):
            try:
                return await cloud.async_get_or_create_cloudhook(hass, webhook_id)
            except Exception as err:  # noqa: BLE001 - noch nicht verbunden: später noch einmal
                _LOGGER.debug("Nabu Casa ist noch nicht bereit: %s", err)
                return ""
    try:
        url = webhook.async_generate_url(hass, webhook_id, allow_internal=False, allow_ip=False)
    except NoURLAvailableError:
        return ""
    return url if url.startswith("https://") else ""


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Webhook anlegen und JUKEIT die Adresse mitteilen."""
    session = async_get_clientsession(hass)
    addon = entry.data[CONF_ADDON].rstrip("/")
    webhook_id = entry.data[CONF_WEBHOOK_ID]

    async def handle(hass: HomeAssistant, webhook_id: str, request) -> web.Response:
        raw = await request.content.read(MAX_BODY + 1)
        if len(raw) > MAX_BODY:
            return web.Response(status=413)
        headers = {k: request.headers[k] for k in HEADERS if k in request.headers}
        try:
            async with session.post(f"{addon}/party/alexa", data=raw, headers=headers, timeout=aiohttp.ClientTimeout(total=7.8)) as resp:
                return web.Response(text=await resp.text(), status=resp.status, content_type="application/json")
        except (aiohttp.ClientError, TimeoutError) as err:
            _LOGGER.warning("JUKEIT antwortet nicht: %s", err or type(err).__name__)
            return web.Response(status=502)

    try:
        async with session.get(f"{addon}/party/alexa/hello", timeout=aiohttp.ClientTimeout(total=8)) as resp:
            if resp.status != 200:
                raise ConfigEntryNotReady(f"JUKEIT antwortet mit {resp.status}")
    except (aiohttp.ClientError, TimeoutError) as err:
        raise ConfigEntryNotReady("JUKEIT ist nicht erreichbar") from err

    webhook.async_register(hass, DOMAIN, entry.title, webhook_id, handle, local_only=False, allowed_methods=["POST"])

    async def announce() -> None:
        """Adresse melden; Nabu Casa braucht nach dem Start einen Moment."""
        for wait in (0, 10, 30, 60, 300, 900):
            await asyncio.sleep(wait)
            if url := await _public_url(hass, webhook_id):
                try:
                    async with session.post(f"{addon}/party/alexa/hello", json={"url": url}, timeout=aiohttp.ClientTimeout(total=8)) as resp:
                        if resp.status == 200:
                            return
                except (aiohttp.ClientError, TimeoutError) as err:
                    _LOGGER.debug("Adresse noch nicht gemeldet: %s", err)
        _LOGGER.warning("Keine https-Adresse von außen gefunden: Home Assistant Link (Nabu Casa) oder eine eigene https-Adresse unter Einstellungen → System → Netzwerk einrichten")

    entry.async_create_background_task(hass, announce(), "jukeit_alexa_announce")
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Webhook abmelden."""
    webhook.async_unregister(hass, entry.data[CONF_WEBHOOK_ID])
    return True


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Beim Entfernen auch die Adresse bei Nabu Casa löschen."""
    if "cloud" in hass.config.components:
        from homeassistant.components import cloud  # noqa: PLC0415

        try:
            await cloud.async_delete_cloudhook(hass, entry.data[CONF_WEBHOOK_ID])
        except Exception as err:  # noqa: BLE001 - gab es dort nicht
            _LOGGER.debug("Keine Adresse bei Nabu Casa gelöscht: %s", err)
