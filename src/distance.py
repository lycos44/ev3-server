import enum
import logging
from ev3dev2.motor import MediumMotor, OUTPUT_D
from ev3dev2.sensor.lego import UltrasonicSensor, TouchSensor
from ev3dev2.sensor import INPUT_1, INPUT_4
from time import sleep

logger = logging.getLogger(__name__)

class TouchSensorWrapper(TouchSensor):
    """wrapper for TouchSensor, necessary for mocking
    """
        
    def is_pressed(self):
        return super().is_pressed

class DSLook(enum.Enum):
    """Enum for distance sensor looking direction.
    """
    Forward = 0
    Left = 100
    Right = -100  
    Backward = -180
    Unknown = 999
    
class Distance:
    """Distance sensor with a motor to rotate it to look in different directions.
    """
    def __init__(self, dm=None, us=None, ts=None):
        if dm and us and ts:
            self._dm = dm
            self._us = us
            self._ts = ts
        else:
            self._dm = MediumMotor(OUTPUT_D); self._dm.stop_action = 'hold'
            self._us = UltrasonicSensor(INPUT_4); self._us.mode = 'US-DIST-CM'
            self._ts = TouchSensorWrapper(INPUT_1)
        
        logger.info('Distance sensor initialized')
        
    def calibrate(self):
        """Calibrates the distance sensor position using the touch sensor.

        Returns:
            str: description of the action performed.
        """
        logger.debug('Calibrating distance sensor')
        logger.debug('Touch sensor pressed = {}. Position: {}'.format(self._ts.is_pressed(), self.get_dm_position()))
        self._dm.reset()
        pos = 0
        self._dm.on(speed=10)
        while self._ts.is_pressed():  # while touch sensor is pressed
            sleep(0.001)
        while not self._ts.is_pressed():  # while touch sensor is not pressed
            sleep(0.001)
        self._dm.off()
        sleep(1)
        
        logger.debug('Touch sensor pressed, stopping motor. Position: {}'.format(self.get_dm_position()))
        pos = abs(self.get_dm_position())
        
        self._dm.on(speed=-10)
        while self._ts.is_pressed():  # while touch sensor is pressed
            sleep(0.001)
        while not self._ts.is_pressed():  # while touch sensor is not pressed
            sleep(0.001)
        self._dm.off()
        sleep(1)
                
        logger.debug('Touch sensor pressed, stopping motor. Position: {}'.format(self.get_dm_position()))
        pos = (pos+abs(self.get_dm_position()))/2+2
        logger.debug('Calculated position: {}'.format(pos))
        self._dm.on_for_degrees(speed=10, degrees=pos)
        self._dm.reset()
        self._dm.off()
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
            DSLook: one of DSLook enum values (Forward, Left, Right, Backward, Unknown).
        """
        if DSLook.Forward.value-10 <= pos <= DSLook.Forward.value+10:
            looking = DSLook.Forward.name
        elif DSLook.Left.value-10 <= -pos <= DSLook.Left.value+10:
            looking = DSLook.Left.name
        elif DSLook.Right.value-10 <= -pos <= DSLook.Right.value+10:
            looking = DSLook.Right.name
        elif (DSLook.Backward.value-10 <= pos <= DSLook.Backward.value+10 
              or -DSLook.Backward.value-10 <= pos <= -DSLook.Backward.value+10):
            looking = DSLook.Backward.name
        else:
            looking = DSLook.Unknown.name
        #logger.debug('Distance sensor position: {}, looking: {}'.format(pos, looking))
        return looking
    
    def get_dm_position(self):
        """Gets the current position of the distance sensor motor.

        Returns:
            int: position of the distance sensor motor.
        """
        return self._dm.position
        
    def look_forward(self):
        """Makes the distance sensor look forward.

        Returns:
            str: description of the action performed.
        """
        self._rotate(DSLook.Forward.value)
        return 'Distance sensor rotated to forward position'
        
    def look_backward(self):
        """Makes the distance sensor look backward.

        Returns:
            str: description of the action performed.
        """
        self._rotate(DSLook.Backward.value)
        return 'Distance sensor rotated to backward position'
        
    def look_left(self):
        """Makes the distance sensor look left.

        Returns:
            str: description of the action performed.
        """
        self._rotate(DSLook.Left.value)
        return 'Distance sensor rotated to left position'
        
    def look_right(self):
        """Makes the distance sensor look right.

        Returns:
            str: description of the action performed.
        """
        self._rotate(DSLook.Right.value)
        return 'Distance sensor rotated to right position'
        
    def _rotate(self, target_pos):
        pos = self.get_dm_position()
        if pos != target_pos:
            degrees = -target_pos - pos
            self._dm.on_for_degrees(speed=10, degrees=degrees)
        logger.debug('Rotated to position: {}, Distance: {} cm'.format(self.get_dm_position(), self._us.value()/10))    
        
