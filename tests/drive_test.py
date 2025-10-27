import unittest
from unittest.mock import patch, MagicMock
from vehicle import Drive

class DriveTest(unittest.TestCase):
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_get_direction(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        sm.position.side_effect = [0, 0, -90, 90, 90, 0, 0, 180, 180]  # Simulate motor position changes
        lm.is_running = True
        rm.is_running = True
        lm.speed = 10
        self.assertEqual(drive.get_direction(), 'Forward')
        self.assertEqual(drive.get_direction(), 'Left')
        self.assertEqual(drive.get_direction(), 'Right')
        lm.speed = -10
        self.assertEqual(drive.get_direction(), 'Backward')

    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_set_speed(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        drive.set_speed(15)
        lm.on.assert_called_with(15)
        rm.on.assert_called_with(15)
        self.assertEqual(drive.set_speed(25), 'Setting speed to 25')
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_drive_forward(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        drive.forward(speed=10)
        lm.on.assert_called()  # Check if motors were activated
        rm.on.assert_called()  # Check if motors were activated
        self.assertEqual(lm.on.call_count, 1)  # Both motors should be turned on
        self.assertEqual(lm.off.call_count, 0) # Both motors should keep running
        self.assertEqual(rm.on.call_count, 1)  # Both motors should be turned on
        self.assertEqual(rm.off.call_count, 0)  # Both motors should keep on running

    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_turn(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        drive.left()
        sm.on.assert_called()  # Check if motors were activated for turning
        self.assertEqual(sm.on.call_count, 1)  # Both motors should be turned on for turning
        self.assertEqual(sm.off.call_count, 1)  # Both motors should be turned off after turning
                
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_calibrate(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        drive.calibrate()
        sm.on.assert_called()  # Check if the steering motor was activated during calibration
        self.assertEqual(sm.on.call_count, 2)  # Motors should be turned on and off multiple times
        self.assertEqual(sm.off.call_count, 3)  # Motors should be turned off multiple times
        self.assertEqual(sm.reset.call_count, 1)  # Reset should be called once
        
        self.assertEqual(lm.on.call_count, 0)  # Motors should be turned on and off multiple times
        self.assertEqual(lm.off.call_count, 1)  # Motors should be turned off multiple times
        self.assertEqual(lm.reset.call_count, 1)  # Reset should be called once

        self.assertEqual(rm.on.call_count, 0)  # Motors should be turned on and off multiple times
        self.assertEqual(rm.off.call_count, 1)  # Motors should be turned off multiple times
        self.assertEqual(rm.reset.call_count, 1)  # Reset should be called once
        