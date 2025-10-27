import unittest
from unittest.mock import patch
from distance import Distance, DSLook

class DistanceTest(unittest.TestCase):
        
    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_get_looking(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        self.assertEqual(dist.get_looking(0), DSLook.Forward.name)  # Assuming initial looking direction is 0
        self.assertEqual(dist.get_looking(90), DSLook.Right.name)
        self.assertEqual(dist.get_looking(-90), DSLook.Left.name)
        self.assertEqual(dist.get_looking(180), DSLook.Backward.name)
        self.assertEqual(dist.get_looking(-180), DSLook.Backward.name) 
        self.assertEqual(dist.get_looking(-18), DSLook.Unknown.name)  # Out of range
        
    @patch('distance.TouchSensorWrapper')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_calibrate(self, dm, us, ts):
        dm.position.side_effect = [275, -85]  # Simulate motor position changes
        ts.is_pressed.side_effect=[False, False, True, False, True] # Simulate touch sensor behavior
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        dist.calibrate()
        dm.on_for_degrees.assert_called()  # Check if motor was activated during calibration
        self.assertEqual(dm.on.call_count, 2)  # Motor should be turned on and off multiple times
        self.assertEqual(dm.off.call_count, 3)  # Motor should be turned off multiple times
        self.assertEqual(ts.is_pressed.call_count, 5)  # Touch sensor should be checked multiple times