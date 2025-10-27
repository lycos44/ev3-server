import unittest
from unittest.mock import patch
from monitor import Monitor

class MonitorTest(unittest.TestCase):

    @patch('vehicle.Vehicle')
    def test_beep(self, vehicle):
        monitor = Monitor(vehicle=vehicle)
        pass        
