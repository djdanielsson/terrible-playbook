from ansible.plugins.inventory import BaseInventoryPlugin, Constructable


class InventoryModule(BaseInventoryPlugin, Constructable):
    """Inventory plugin fixture used only as source."""

    NAME = "apme_fixture"

    def example(self, variables):
        return self._compose("fixture_color", variables, disable_lookups=True)
