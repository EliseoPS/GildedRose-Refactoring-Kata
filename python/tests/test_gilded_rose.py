# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    # def test_foo(self):
    #     items = [Item("foo", 0, 0)]
    #     gilded_rose = GildedRose(items)
    #     gilded_rose.update_quality()
    #     self.assertEqual("fixme", items[0].name)

    # --- TESTS PARA ÍTEMS NORMALES ---
    
    def test_item_normal_degrada_uno_antes_de_vencer(self):
        items = [Item("Pastel de Carne", sell_in=5, quality=10)]
        GildedRose(items).update_quality()
        assert items[0].quality == 9
        assert items[0].sell_in == 4

    def test_item_normal_degrada_doble_al_vencer(self):
        items = [Item("Manzana", sell_in=0, quality=10)]
        GildedRose(items).update_quality()
        assert items[0].quality == 8
        assert items[0].sell_in == -1

    def test_calidad_nunca_es_negativa(self):
        items = [Item("Leche Caducada", sell_in=-1, quality=0)]
        GildedRose(items).update_quality()
        assert items[0].quality == 0

    # --- TESTS PARA AGED BRIE ---

    def test_aged_brie_aumenta_calidad_con_el_tiempo(self):
        items = [Item("Aged Brie", sell_in=10, quality=20)]
        GildedRose(items).update_quality()
        assert items[0].quality == 21

    def test_aged_brie_no_pasa_de_cincuenta(self):
        items = [Item("Aged Brie", sell_in=5, quality=50)]
        GildedRose(items).update_quality()
        assert items[0].quality == 50

    # --- TESTS PARA SULFURAS (LEGENDARIO) ---

    def test_sulfuras_mantiene_calidad_y_sell_in(self):
        items = [Item("Sulfuras, Hand of Ragnaros", sell_in=10, quality=80)]
        GildedRose(items).update_quality()
        assert items[0].quality == 80
        assert items[0].sell_in == 10

    # --- TESTS PARA BACKSTAGE PASSES ---

    def test_backstage_aumenta_normal_mas_de_diez_dias(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", sell_in=15, quality=20)]
        GildedRose(items).update_quality()
        assert items[0].quality == 21

    def test_backstage_aumenta_doble_entre_diez_y_cinco_dias(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", sell_in=10, quality=20)]
        GildedRose(items).update_quality()
        assert items[0].quality == 22

    def test_backstage_aumenta_triple_entre_cinco_y_cero_dias(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", sell_in=5, quality=20)]
        GildedRose(items).update_quality()
        assert items[0].quality == 23

    def test_backstage_calidad_cae_a_cero_tras_concierto(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", sell_in=0, quality=30)]
        GildedRose(items).update_quality()
        assert items[0].quality == 0

    # def test_calidad_maxima_inicial_debe_ser_cincuenta(self):
    #     items = [Item("Vino Barato", sell_in=10, quality=60)]
    #     GildedRose(items).update_quality()
        
    #     self.assertEqual(50, items[0].quality)

    # def test_sulfuras_siempre_debe_tener_calidad_ochenta(self):
    #     items = [Item("Sulfuras, Hand of Ragnaros", sell_in=0, quality=10)]
    #     GildedRose(items).update_quality()
        
    #     self.assertEqual(80, items[0].quality)

        
if __name__ == '__main__':
    unittest.main()
