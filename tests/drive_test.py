import unittest
from unittest.mock import patch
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
    def test_get_position(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)
        
        pos = drive.get_position()
        
        self.assertIsNotNone(pos)

    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_get_speed(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        drive._left_motor.speed = 25
        self.assertIsInstance(drive, Drive)

        self.assertEqual(drive.get_speed(), 25)

        self.assertEqual(drive.set_speed(25), 'Setting speed to 25')
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_set_speed(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        drive.set_speed(25)

        lm.on.assert_called_with(25)
        rm.on.assert_called_with(25)
        self.assertEqual(drive.set_speed(25), 'Setting speed to 25')
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_is_not_moving(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        drive._left_motor.state = drive._left_motor.STATE_STALLED
        self.assertIsInstance(drive, Drive)
        
        self.assertTrue(drive.is_not_moving())
        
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

    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_forward(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        self.assertEqual(drive.forward(), 'Driving forward at speed 30')

        lm.on.assert_called_with(30)  # Check if motors were activated for turning
        rm.on.assert_called_with(30)  # Check if motors were activated for turning
        self.assertEqual(lm.on.call_count, 1)  # Motors should be turned on and off multiple times
        self.assertEqual(lm.off.call_count, 0)  # Motors should be turned off multiple times

        self.assertEqual(rm.on.call_count, 1)  # Motors should be turned on and off multiple times
        self.assertEqual(rm.off.call_count, 0)  # Motors should be turned off multiple times
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_backward(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        self.assertEqual(drive.backward(), 'Driving backward at speed -30')

        lm.on.assert_called_with(-30)  # Check if motors were activated for turning
        rm.on.assert_called_with(-30)  # Check if motors were activated for turning
        self.assertEqual(lm.on.call_count, 1)  # Motors should be turned on and off multiple times
        self.assertEqual(lm.off.call_count, 0)  # Motors should be turned off multiple times
        self.assertEqual(rm.on.call_count, 1)  # Motors should be turned on and off multiple times
        self.assertEqual(rm.off.call_count, 0)  # Motors should be turned off multiple times
        
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_left(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        drive.left()

        sm.on.assert_called()  # Check if motors were activated for turning
        self.assertEqual(sm.on.call_count, 1)  # steering motor should be turned on for turning
        self.assertEqual(sm.off.call_count, 1)  # steering motor should be turned off after turning
                
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_right(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        drive.right()

        sm.on.assert_called()  # Check if motors were activated for turning
        self.assertEqual(sm.on.call_count, 1)  # steering motor should be turned on for turning
        self.assertEqual(sm.off.call_count, 1)  # steering motor should be turned off after turning
                
    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_straight_ahead(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        drive.straight_ahead()

        self.assertEqual(sm.on_for_degrees.call_count, 1) 

    @patch('ev3dev2.motor.MediumMotor')
    @patch('ev3dev2.motor.LargeMotor')
    @patch('ev3dev2.motor.LargeMotor')
    def test_stop(self, lm, rm, sm):
        drive = Drive(lm=lm, rm=rm, sm=sm)
        self.assertIsInstance(drive, Drive)

        drive.stop()

        self.assertEqual(sm.stop.call_count, 1)  # steering motor should be turned off for stopping
        self.assertEqual(lm.stop.call_count, 1)  # left motor should be turned off for stopping
        self.assertEqual(rm.stop.call_count, 1)  # right motor should be turned off for stopping
                
        