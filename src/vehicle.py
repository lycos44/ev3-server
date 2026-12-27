from os import name

import logging
import json
import threading
from distance import Distance
from monitor import Monitor
from drive import Drive
from status import Status
from color import Color
from gyro import Gyro

logger = logging.getLogger(__name__)

class VehicleController:
    """VehicleController class to interface with the Vehicle instance.
    """
    def __init__(self, vehicle):
        self._vehicle = vehicle
 
    def status(self):
        """Returns the current status of the vehicle.

        Returns:
            str: JSON representation of the current status of the car.
        """
        status = self._vehicle.status()
        return json.dumps(status.__dict__)   

    def look_ahead(self):
        """Makes the distance sensor look ahead.
        
        Returns:
            str: description of the action performed.
        """
        return self._vehicle.look_ahead()
    
    def look_left(self):
        """Makes the distance sensor look left.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.look_left()
    
    def look_right(self):
        """Makes the distance sensor look right.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.look_right()
    
    def drive_forward(self, speed=30):
        """Makes the vehicle drive forward at the specified speed.

        Args:
            speed (int, optional): driving motors speed. Defaults to 30.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.drive_forward(speed)
    
    def drive_backward(self, speed=30):
        """Makes the vehicle drive backward at the specified speed.

        Args:
            speed (int, optional): driving motor speed. Defaults to 30.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.drive_backward(speed)
    
    def stop(self):
        """Stops the vehicle.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.stop()
    
    def turn_left(self):
        """Makes the vehicle turn left.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.turn_left()
    
    def turn_right(self):
        """Makes the vehicle turn right.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.turn_right()

    def turn_ahead(self):
        """Centers the vehicle steering.

        Returns:
            str: description of the action performed.
        """
        return self._vehicle.turn_ahead()

class Vehicle:
    """Vehicle class to control the EV3 robot car with sensors and motors.
    """
    def __init__(self, drive=None, distance=None, color=None, gyro=None, monitor=None):
        if drive or distance or color or gyro or monitor:
            self._drive = drive
            self._distance = distance
            self._color = color
            self._gyro = gyro
        else:
            self._drive = Drive()
            self._distance = Distance()
            self._color = Color()
            self._gyro = Gyro()
            self._monitoring_thread = threading.Thread(target=Monitor(self).__handle__, args=[], name="MonitorThread")
            self._monitoring_thread.start()
            if self._monitoring_thread:
                logger.info('Vehicle monitoring thread started')
        logger.info('Vehicle initialized')
        
    def close(self):
        """Closes the vehicle by stopping the monitoring thread and shutting down the motors.

        Returns:
            str: description of the action performed.
        """
        self._monitoring_thread.do_run = False
        if self._monitoring_thread:
            self._monitoring_thread.join(timeout=1)
            logger.info('Vehicle monitoring thread stopped')
        self._drive.stop()
        logger.info('Vehicle closed')
        
    def calibrate(self):
        """Calibrates the distance sensor and steering motor.

        Returns:
            str: description of the action performed.
        """
        msg1 = self._distance.calibrate()
        msg2 = self._drive.calibrate()
        return msg1 + '; ' + msg2
        
    def status(self):
        """Gets the current status of the vehicle.

        Returns:
            str: JSON representation of the current status.
        """
        status = Status(
            self.get_driving_dir(), 
            self.get_turning_dir(),
            self.get_speed(), 
            self.get_looking_dir(self._distance.get_dm_position()), 
            self.get_distance(), 
            self.get_position(),
            self.get_color(), 
            self.get_angle()
        )
        return status
    
    def get_position(self):
        """Gets the current position of the vehicle.

        Returns:
            dict: dictionary with left and right motor positions.
        """
        return self._drive.get_position()
    
    def get_color(self):
        """Gets the current color detected by the color sensor.

        Returns:
            str: color name.
        """
        if self._color:
            return self._color.get_color()
        return 'unknown'
    
    def get_angle(self):
        """Gets the current angle from the gyro sensor.

        Returns:
            int: angle in degrees.
        """
        return self._gyro.get_angle() 
    
    def get_looking_dir(self, pos):
        """Gets the current direction the distance sensor is looking.

        Returns:
            str: looking direction.
        """
        return self._distance.get_looking(pos)
    
    def get_driving_dir(self):
        """Gets the current driving direction of the vehicle.

        Returns:
            str: driving direction.
        """
        return self._drive.get_drive_dir()
    
    def get_turning_dir(self):
        """Gets the current turning direction of the vehicle.

        Returns:
            str: turning direction.
        """
        return self._drive.get_turn_dir()
    
    def get_distance(self):
        """Gets the current distance from the distance sensor.

        Returns:
            float:  distance in cm.
        """
        return self._distance.get_distance()

    def set_speed(self, speed=20):
        """Sets the driving speed of the vehicle.

        Args:
            speed (int, optional): speed. Defaults to 20.

        Returns:
            str: description of the action performed.
        """
        return self._drive.set_speed(speed)

    def get_speed(self):
        """Gets the current speed of the vehicle.

        Returns:
            int: speed of the vehicle.
        """
        return self._drive.get_speed()
        
    def is_not_moving(self):
        """Checks if the vehicle is not moving.

        Returns:
            bool: True if the vehicle is not moving, False otherwise.
        """
        return self._drive.is_not_moving()

    def look_ahead(self):
        """Makes the distance sensor look ahead.

        Returns:
            str: description of the action performed.
        """
        return self._distance.look_ahead()

    def look_left(self):
        """Makes the distance sensor look left.

        Returns:
            str: description of the action performed.
        """
        return self._distance.look_left()
    
    def look_right(self):
        """Makes the distance sensor look right.

        Returns:
            str: description of the action performed.
        """
        return self._distance.look_right()
    
    def drive_forward(self, speed=30):
        """Makes the vehicle drive forward at the specified speed.

        Args:
            speed (int, optional): speed. Defaults to 30.

        Returns:
            str: description of the action performed.
        """
        return self._drive.forward(speed)
    
    def drive_backward(self, speed=30):
        """Makes the vehicle drive backward at the specified speed.

        Args:
            speed (int, optional): speed. Defaults to 30.

        Returns:
            str: description of the action performed.
        """
        return self._drive.backward(speed)
    
    def stop(self):
        """Stops the vehicle.

        Returns:
            str: description of the action performed.
        """
        #self._distance.look_forward()
        self._drive.stop()
        return 'vehicle stopped'

    def turn_left(self):
        """Makes the vehicle turn left.

        Returns:
            str: description of the action performed.
        """
        return self._drive.left()
    def turn_right(self):
        """Makes the vehicle turn right.

        Returns:
            str: description of the action performed.
        """
        return self._drive.right()

    def turn_ahead(self):
        """Centers the vehicle steering.

        Returns:
            str: description of the action performed.
        """
        return self._drive.ahead()
