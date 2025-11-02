from __future__ import annotations

from datetime import date
from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

class EnedisDailySensor(CoordinatorEntity, SensorEntity):
    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_name = "Consommation Linky (jour)"
        self._attr_native_unit_of_measurement = "kWh"
        self._attr_has_entity_name = True
        self._attr_unique_id = f"enedis_linky_{coordinator.entry.entry_id}_day"

    @property
    def native_value(self):
        today = date.today().isoformat()
        return self.coordinator.data.get(today)

    @property
    def extra_state_attributes(self):
        return {"history": self.coordinator.data}