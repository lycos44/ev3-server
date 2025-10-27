import unittest
from unittest.mock import patch
from vehicle import Vehicle

class VehicleTest(unittest.TestCase):
    
    @patch('distance.Distance')
    @patch('drive.Drive')
    def test_calibrate(self, drive, distance):
        drive.calibrate.return_value = 'drive calibrated'
        distance.calibrate.return_value = 'distance calibrated'
        vehicle = Vehicle(drive=drive, distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.calibrate(), 'distance calibrated; drive calibrated')
        
        self.assertEqual(distance.calibrate.call_count, 1)
        self.assertEqual(drive.calibrate.call_count, 1)
        
    @patch('gyro.Gyro')
    @patch('color.Color')
    @patch('distance.Distance')
    @patch('drive.Drive')
    def test_status(self, drive, distance, color, gyro):
        drive.get_direction.return_value = 'Forward'
        drive.get_speed.return_value = 15
        distance.get_looking.return_value = 'Forward'
        distance.get_distance.return_value = 10.0
        drive.get_position.return_value = 50
        color.get_color.return_value = 'White'
        gyro.get_angle.return_value = 8
        vehicle = Vehicle(drive=drive, distance=distance, color=color, gyro=gyro)
        self.assertIsInstance(vehicle, Vehicle)
        
        status = vehicle.status()
        
        self.assertIsNotNone(status)
        self.assertEqual(status.direction, 'Forward')
        self.assertEqual(status.speed, 15)
        self.assertEqual(status.looking, 'Forward')
        self.assertEqual(status.distance, 10.0)
        self.assertEqual(status.position, 50)
        self.assertEqual(status.color, 'White')
        self.assertEqual(status.angle, 8)
        
    @patch('drive.Drive')
    def test_get_position(self, drive):
        drive.get_position.return_value = 111
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_position(), 111)
        
        self.assertEqual(drive.get_position.call_count, 1)

    @patch('color.Color')
    def test_get_color(self, color):
        color.get_color.return_value = 'Green'
        vehicle = Vehicle(color=color)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_color(), 'Green')
        
        self.assertEqual(color.get_color.call_count, 1)

    @patch('gyro.Gyro')
    def test_get_angle(self, gyro):
        gyro.get_angle.return_value = 3
        vehicle = Vehicle(gyro=gyro)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_angle(), 3)
        
        self.assertEqual(gyro.get_angle.call_count, 1)

    @patch('distance.Distance')
    def test_get_looking_dir(self, distance):
        distance.get_looking.return_value = 'Forward'
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_looking_dir(0), 'Forward')
        
        self.assertEqual(distance.get_looking.call_count, 1)

    @patch('drive.Drive')
    def test_get_driving_dir(self, drive):
        drive.get_direction.return_value = 'Forward'
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_driving_dir(), 'Forward')
        
        self.assertEqual(drive.get_direction.call_count, 1)

    @patch('distance.Distance')
    def test_get_distance(self, distance):
        distance.get_distance.return_value = 10.0
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_distance(), 10.0)
        
        self.assertEqual(distance.get_distance.call_count, 1)

    @patch('drive.Drive')
    def test_set_speed(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.set_speed(10.0))
        
        self.assertEqual(drive.set_speed.call_count, 1)
        
    @patch('drive.Drive')
    def test_get_speed(self, drive):
        drive.get_speed.return_value = 10.0
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.get_speed(), 10.0)
        
        self.assertEqual(drive.get_speed.call_count, 1)
        
    @patch('drive.Drive')
    def test_is_not_moving(self, drive):
        drive.is_not_moving.return_value = False
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertEqual(vehicle.is_not_moving(), False)
        
        self.assertEqual(drive.is_not_moving.call_count, 1)
        
    @patch('distance.Distance')
    def test_look_forward(self, distance):
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.look_forward())
        
        self.assertEqual(distance.look_forward.call_count, 1)

    @patch('distance.Distance')
    def test_look_backward(self, distance):
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.look_backward())
        
        self.assertEqual(distance.look_backward.call_count, 1)

    @patch('distance.Distance')
    def test_look_left(self, distance):
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.look_left())
        
        self.assertEqual(distance.look_left.call_count, 1)

    @patch('distance.Distance')
    def test_look_right(self, distance):
        vehicle = Vehicle(distance=distance)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.look_right())
        
        self.assertEqual(distance.look_right.call_count, 1)

    @patch('drive.Drive')
    def test_drive_forward(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.drive_forward(25))
        
        self.assertEqual(drive.forward.call_count, 1)

    @patch('drive.Drive')
    def test_drive_backward(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.drive_backward(25))
        
        self.assertEqual(drive.backward.call_count, 1)

    @patch('drive.Drive')
    def test_stop(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.stop())
        
        self.assertEqual(drive.stop.call_count, 1)

    @patch('drive.Drive')
    def test_turn_left(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.turn_left())
        
        self.assertEqual(drive.left.call_count, 1)

    @patch('drive.Drive')
    def test_turn_right(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.turn_right())
        
        self.assertEqual(drive.right.call_count, 1)

    @patch('drive.Drive')
    def test_turn_straight_ahead(self, drive):
        vehicle = Vehicle(drive=drive)
        self.assertIsInstance(vehicle, Vehicle)
        
        self.assertIsNotNone(vehicle.turn_straight_ahead())
        
        self.assertEqual(drive.straight_ahead.call_count, 1)
