import unittest
from unittest.mock import patch
from distance import Distance, DSLook

class DistanceTest(unittest.TestCase):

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
        
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_get_distance(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        us.value.return_value = 250  # Simulate ultrasonic sensor reading
        
        distance = dist.get_distance()
        
        self.assertEqual(distance, 25.0)  # Distance should be 25.0 cm
                        
    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_get_looking(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        
        self.assertEqual(dist.is_looking_forward(0), True)  # Assuming initial looking direction is 0
        self.assertEqual(dist.is_looking_right(90), True)
        self.assertEqual(dist.is_looking_left(-90), True)
        
    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_get_dm_position(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        dist._dm.position = 55
        
        pos = dist.get_dm_position()
        
        self.assertEqual(pos, 55)
            
    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_look_forward(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        
        dist.look_forward()
        
        self.assertEqual(dm.on_for_degrees.call_count, 1)

    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_look_left(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)
        
        dist.look_left()
        
        self.assertEqual(dm.on_for_degrees.call_count, 1)

    @patch('ev3dev2.sensor.lego.TouchSensor')
    @patch('ev3dev2.sensor.lego.UltrasonicSensor')
    @patch('ev3dev2.motor.MediumMotor')
    def test_look_right(self, dm, us, ts):
        dist = Distance(dm=dm, us=us, ts=ts)
        self.assertIsInstance(dist, Distance)

        dist.look_right()
        
        self.assertEqual(dm.on_for_degrees.call_count, 1)