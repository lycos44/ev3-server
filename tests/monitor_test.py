import unittest
from unittest.mock import patch
from distance import LookDirection
from drive import DriveDirection, TurnDirection
import monitor
#from monitor import Monitor

class MonitorTest(unittest.TestCase):

    @patch('ev3dev2.sound.Sound')
    @patch('vehicle.Vehicle')
    def test_beep(self, vehicle, sound):
        moni = monitor.Monitor(vehicle=vehicle, sound=sound)
        
        moni.beep()
        
        self.assertEqual(sound.beep.call_count, 1)

    @patch('ev3dev2.sound.Sound')
    @patch('vehicle.Vehicle')
    def test_check_distance(self, vehicle, sound):
        mon = monitor.Monitor(vehicle=vehicle, sound=sound)
        
        alert = mon.check_distance(20, DriveDirection.FORWARD.name, TurnDirection.AHEAD.name, LookDirection.AHEAD.name)
        
        self.assertEqual(alert, 'Alert! Object detected at {} cm'.format(20))
                
    @patch('ev3dev2.sound.Sound')
    @patch('vehicle.Vehicle')
    def test_warning_dist(self, vehicle, sound):
        mon = monitor.Monitor(vehicle=vehicle, sound=sound)
        
        dist = mon.get_warning_dist(30, 100)
        
        self.assertEqual(dist, 40)
        
    @patch('ev3dev2.sound.Sound')
    @patch('vehicle.Vehicle')
    def test_check_blocked(self, vehicle, sound):
        vehicle.is_not_moving.return_value = False
        mon = monitor.Monitor(vehicle=vehicle, sound=sound)
        
        self.assertRaises(monitor.VehicleStoppedException, mon.check_blocked, 50, 50, DriveDirection.FORWARD.name)