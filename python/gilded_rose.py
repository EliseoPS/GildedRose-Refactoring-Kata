# -*- coding: utf-8 -*-
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"

class ItemUpdater:
    """Clase base que define la interfaz para todos los updaters."""
    def __init__(self, item):
        self.item = item

    def update(self):
        raise NotImplementedError("Cada updater debe implementar su propio método update")

class NormalItemUpdater(ItemUpdater):
    def update(self):
        self.item.sell_in -= 1
        degradation = 2 if self.item.sell_in < 0 else 1
        self.item.quality = max(0, self.item.quality - degradation)

class AgedBrieUpdater(ItemUpdater):
    def update(self):
        self.item.sell_in -= 1
        improvement = 2 if self.item.sell_in < 0 else 1
        self.item.quality = min(50, self.item.quality + improvement)

class ConjuredItemUpdater(ItemUpdater):
    def update(self):
        self.item.sell_in -= 1
        degradation = 4 if self.item.sell_in < 0 else 2
        self.item.quality = max(0, self.item.quality - degradation)

class SulfurasUpdater(ItemUpdater):
    def update(self):
        # Sulfuras es inmutable, no hace nada
        pass

class BackstagePassUpdater(ItemUpdater):
    def update(self):
        self.item.sell_in -= 1
        if self.item.sell_in < 0:
            self.item.quality = 0
        elif self.item.sell_in < 5:
            self.item.quality = min(50, self.item.quality + 3)
        elif self.item.sell_in < 10:
            self.item.quality = min(50, self.item.quality + 2)
        else:
            self.item.quality = min(50, self.item.quality + 1)

class UpdaterFactory:
    """Fábrica encargada de decidir qué estrategia aplicar según el nombre del ítem."""
    _registry = {
        AGED_BRIE: AgedBrieUpdater,
        SULFURAS: SulfurasUpdater,
        BACKSTAGE_PASSES: BackstagePassUpdater,
    }

    @classmethod
    def for_item(cls, item):
        # Si el nombre no está en el registro, devolvemos el updater para ítems normales
        updater_class = cls._registry.get(item.name, NormalItemUpdater)
        return updater_class(item)

UpdaterFactory._registry["Conjured Mana Cake"] = ConjuredItemUpdater

class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            # La Factory nos da el objeto correcto y le ordenamos actualizarse
            UpdaterFactory.for_item(item).update()
class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
