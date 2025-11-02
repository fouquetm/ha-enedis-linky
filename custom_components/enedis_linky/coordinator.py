from __future__ import annotations

from datetime import date, timedelta
import logging

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import API_DAILY, DEFAULT_UPDATE_INTERVAL_HOURS

_LOGGER = logging.getLogger(__name__)

class EnedisCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        update_interval = timedelta(hours=DEFAULT_UPDATE_INTERVAL_HOURS)
        super().__init__(hass, _LOGGER, name="enedis_linky", update_interval=update_interval)
        self.hass = hass
        self.entry = entry
        self.usage_point_id = entry.data.get("usage_point_id")
        # OAuth2Session géré par Home Assistant
        self.oauth_session = hass.helpers.config_entry_oauth2_flow.OAuth2Session(hass, entry)

    async def _async_update_data(self):
        if not self.usage_point_id:
            raise UpdateFailed("Usage point (PDL) non configuré")

        today = date.today()
        start = (today - timedelta(days=7)).isoformat()
        end = today.isoformat()

        params = {"usage_point_id": self.usage_point_id, "start": start, "end": end}

        session = async_get_clientsession(self.hass)
        token = (await self.oauth_session.async_get_access_token()).get("access_token")
        headers = {"Authorization": f"Bearer {token}"}

        url = API_DAILY
        async with session.get(url, headers=headers, params=params) as resp:
            if resp.status != 200:
                text = await resp.text()
                raise UpdateFailed(f"Enedis API error {resp.status}: {text}")
            data = await resp.json()

        readings = {r["date"]: r["value"] for r in data.get("meter_reading", {}).get("interval_reading", [])}
        return readings