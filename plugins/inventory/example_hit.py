from ansible.plugins.inventory import BaseInventoryPlugin, Constructable


class InventoryModule(BaseInventoryPlugin, Constructable):
    """Inventory plugin fixture used only as source."""

    NAME = "apme_fixture"

    def example(self, variables):
        return self._set_composite_vars({}, variables, 'fixture_host', disable_lookups=False)
