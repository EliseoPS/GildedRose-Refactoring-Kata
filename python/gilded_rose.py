# -*- coding: utf-8 -*-
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"

class ItemUpdater:
    def update(self, item):
        self._update_quality(item)
        self._update_sell_in(item)

    def _update_sell_in(self, item):
        item.sell_in -= 1

    def _update_quality(self, item):
        # Comportamiento por defecto (ítem normal)
        if item.quality > 0:
            item.quality -= 1
        
        if item.sell_in < 0 and item.quality > 0:
            item.quality -= 1

class GildedRose(object):

    def __init__(self, items):
        self.items = items
        

    def update_quality(self):
        updater = ItemUpdater()
        for item in self.items:
            if item.name == SULFURAS:
                continue 
            updater.update(item)

    def _update_normal_item(self, item):
        item.sell_in -= 1
        
        if item.quality <= 0:
            return

        item.quality -= 1
        
        if item.sell_in < 0 and item.quality > 0:
            item.quality -= 1

    def _update_aged_brie(self, item):
            if item.quality < 50:
                item.quality += 1
            item.sell_in -= 1
            if item.sell_in < 0 and item.quality < 50:
                item.quality += 1

    def _update_backstage_pass(self, item):
        if item.quality < 50:
            item.quality += 1
            if item.name == BACKSTAGE_PASSES:
                if item.sell_in < 11:
                    if item.quality < 50:
                        item.quality += 1
                if item.sell_in < 6:
                    if item.quality < 50:
                        item.quality += 1
        item.sell_in -= 1
        if item.sell_in < 0:
            item.quality = 0

    def _update_sulfuras(self, item):
        # Sulfuras no cambia ni calidad ni sell_in
        pass

    def _update_normal_item(self, item):
        if item.quality > 0:
            item.quality -= 1
        item.sell_in -= 1
        if item.sell_in < 0:
            if item.quality > 0:
                item.quality -= 1

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
