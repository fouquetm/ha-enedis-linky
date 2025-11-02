from __future__ import annotations

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers import config_entry_oauth2_flow
from homeassistant.core import callback
from .const import DOMAIN

DOMAIN_CONST = DOMAIN

class EnedisOAuth2FlowHandler(config_entry_oauth2_flow.AbstractOAuth2FlowHandler, domain=DOMAIN_CONST):
    """Handle an OAuth2 config flow for Enedis Linky."""

    DOMAIN = DOMAIN_CONST

    async def async_oauth_create_entry(self, data: dict):
        """Create entry after OAuth2 flow completes.

        data contains tokens managed by Home Assistant's oauth helper.
        We add usage_point_id (PDL) stored previously in self._data.
        """
        # usage_point_id was stored in self._data during the initial step
        usage_point_id = self._data.get("usage_point_id")
        entry_data = {**data}
        if usage_point_id:
            entry_data["usage_point_id"] = usage_point_id
        return self.async_create_entry(title="Enedis Linky", data=entry_data)

    async def async_step_user(self, user_input=None):
        """First step: ask user for PDL (usage_point_id) and start OAuth2."""
        if user_input is None:
            schema = vol.Schema({vol.Required("usage_point_id"): str})
            return self.async_show_form(step_id="user", data_schema=schema)

        # store usage_point_id to be used after OAuth completes
        self._data = {"usage_point_id": user_input["usage_point_id"]}
        # Continue to OAuth handled by HA (AbstractOAuth2FlowHandler)
        return await self.async_step_init()

class EnedisReauthHandler(config_entries.ConfigFlow, domain=DOMAIN_CONST):
    """Simple reauth placeholder (not used when using AbstractOAuth2FlowHandler directly)."""
    VERSION = 1

    async def async_step_reauth(self, data):
        return await self.async_step_user()

    async def async_step_user(self, user_input=None):
        return self.async_abort(reason="reauth_unsupported")