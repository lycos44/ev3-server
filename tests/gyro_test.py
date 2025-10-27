import unittest
from unittest.mock import patch
from gyro import Gyro

class GyroTest(unittest.TestCase):

    @patch('ev3dev2.sensor.lego.GyroSensor')
    def test_get(self, gs):
        gyro = Gyro(gs=gs)
        gyro._gs.angle = 9
        self.assertIsInstance(gyro, Gyro)
        
        angle = gyro.get_angle()
        
        self.assertEqual(angle, 9)
        
