import unittest
from unittest.mock import patch
from color import Color

class ColorTest(unittest.TestCase):

    @patch('ev3dev2.sensor.lego.ColorSensor')
    def test_get(self, cs):
        cs.color_name = 'Green'
        color = Color(cs=cs)
        self.assertIsInstance(color, Color)
        
        color_name = color.get_color()
        
        self.assertEqual(color_name, 'Green')
        
