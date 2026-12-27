import enum
import logging
from ev3dev2.motor import MediumMotor, OUTPUT_D
from ev3dev2.sensor.lego import UltrasonicSensor
from ev3dev2.sensor import INPUT_1, INPUT_4
from time import sleep

logger = logging.getLogger(__name__)

class LookDirection(enum.Enum):
    """Enum for look direction.
    """
    LEFT = -1
    AHEAD = 0
    RIGHT = 1

class Distance:
    LOOKING_SPEED = 10
    POSITION_TOLERANCE = 5
        
    """Distance sensor with a motor to rotate it to look in different directions.
    """
    def __init__(self, dm=None, us=None):
        if dm and us:
            self._dm = dm
            self._us = us
        else:
            self._dm = MediumMotor(OUTPUT_D); self._dm.stop_action = 'hold'
            self._us = UltrasonicSensor(INPUT_4); self._us.mode = 'US-DIST-CM'
        
        self._dm_max = 0
        logger.info('Distance sensor initialized')
        
    def calibrate(self, speed=LOOKING_SPEED):
        """Calibrates the distance sensor position.

        Returns:
            str: description of the action performed.
        """
        logger.debug('Calibrating distance sensor')
        self._dm.reset()
        pos = 0
        self._dm.on(speed=speed*LookDirection.RIGHT.value)   # right direction
        self._dm.wait_until_not_moving()
        self._dm.off()
        sleep(1)
        
        logger.debug('distance motor stopped. Position: {}'.format(self.get_dm_position()))
        pos = abs(self.get_dm_position())
        
        self._dm.on(speed=speed*LookDirection.LEFT.value)  # left direction
        self._dm.wait_until_not_moving()
        self._dm.off()
        sleep(1)
                
        logger.debug('distance motor stopped. Position: {}'.format(self.get_dm_position()))
        self._dm_max = (pos+abs(self.get_dm_position()))/2+2
        logger.debug('Calculated position: {}'.format(self._dm_max))
        self._dm.on_for_degrees(speed=speed, degrees=self._dm_max) # center position
        self._dm.off()
        self._dm.reset()
        logger.debug('Position: {}, Distance: {} cm'.format(self.get_dm_position(), self._us.value()/10))

        return 'Distance sensor calibrated'
        
    def get_distance(self):
        """Gets the current distance to the next object in cm.

        Returns:
            float: distance in cm.
        """
        distance = self._us.value()/10
        #logger.debug('Distance: {} cm'.format(distance))
        return distance
    
    def get_looking(self, pos):
        """Gets the current direction the distance sensor is looking.

        Returns:
            str: looking direction.
        """
        if self.is_looking_ahead(pos):
            return LookDirection.AHEAD.name
        elif self.is_looking_left(pos):
            return LookDirection.LEFT.name
        elif self.is_looking_right(pos):
            return LookDirection.RIGHT.name
        else:
            return 'Unknown'
        
    def is_looking_ahead(self, pos):
        """Checks if the distance sensor is looking ahead.

        Returns:
            bool: True if the sensor is looking ahead, False otherwise.
        """
        if -5 <= pos <= 5:
            return True
        return False
    
    def is_looking_left(self, pos):
        """Checks if the distance sensor is looking left.

        Returns:
            bool: True if the sensor is looking left, False otherwise.
        """
        if pos <= -5:
            return True
        return False
    
    def is_looking_right(self, pos):
        """Checks if the distance sensor is looking right.

        Returns:
            bool: True if the sensor is looking right, False otherwise.
        """
        if pos >= 5:
            return True
        return False
    
    def get_dm_position(self):
        """Gets the current position of the distance sensor motor.

        Returns:
            int: position of the distance sensor motor.
        """
        return self._dm.position
        
    def look_ahead(self):
        """Makes the distance sensor look ahead.

        Returns:
            str: description of the action performed.
        """
        self._rotate(target=LookDirection.AHEAD.value)
        return 'Distance sensor rotated to ahead position'
        
    def look_left(self):
        """Makes the distance sensor look left.

        Returns:
            str: description of the action performed.
        """
        self._rotate(target=LookDirection.LEFT.value)
        return 'Distance sensor rotated to left position'
        
    def look_right(self):
        """Makes the distance sensor look right.

        Returns:
            str: description of the action performed.
        """
        self._rotate(target=LookDirection.RIGHT.value)
        return 'Distance sensor rotated to right position'
        
    def _rotate(self, target, speed=LOOKING_SPEED):
        pos = self.get_dm_position()
        logger.debug('Start rotation at position: {}, target: {}'.format(pos, target)) 
        if(target == LookDirection.AHEAD.value):
            self._dm.on_for_degrees(speed=speed, degrees=-pos)
        else:
            self._dm.on(speed=speed*target)
            self._dm.wait_until_not_moving()
        
        self._dm.off()

        logger.debug('Rotated to position: {}, target: {}'.format(self.get_dm_position(), target))    
        
