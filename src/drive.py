import enum
import logging
from ev3dev2.motor import LargeMotor, MediumMotor, OUTPUT_A, OUTPUT_B, OUTPUT_C
from time import sleep
from ev3dev2.sensor.lego import UltrasonicSensor
from ev3dev2.sensor import INPUT_1

logger = logging.getLogger(__name__)

class MediumMotorWrapper(MediumMotor):
    """wrapper for MediumMotor, necessary for mocking
    """
    def position(self):
        return super().position

class DriveDirection(enum.Enum):
    """Enum for drive direction.
    """
    BACKWARD = -1
    STOPPED = 0
    FORWARD = 1
    
class TurnDirection(enum.Enum):
    """Enum for turn direction.
    """
    LEFT = -1
    AHEAD = 0
    RIGHT = 1
    
class Drive:
    """Drive class to control the vehicle movement and steering.
    """
    STEERING_SPEED = 10
    DRIVING_SPEED = 30
    CENTER_POSITION = 0
    STEERING_TOLERANCE = 5
    
    steering_adjust = 5  # degrees to the left of the calculated center position to compensate for the steering mechanism not being perfectly centered
    
    def __init__(self, lm=None, rm=None, sm=None):
        if lm and rm and sm:
            self._left_motor = lm
            self._right_motor = rm
            self._steering_motor = sm
        else:
            self._left_motor = LargeMotor(OUTPUT_A); self._left_motor.stop_action = 'hold'
            self._right_motor = LargeMotor(OUTPUT_B); self._right_motor.stop_action = 'hold'; self._right_motor.polarity = 'inversed'
            self._steering_motor = MediumMotorWrapper(OUTPUT_C); self._steering_motor.stop_action = 'hold'

        logger.info('Drive initialized')
        
    def get_drive_dir(self):
        """Gets the current driving direction based on motor states and steering position.

        Returns:
            DriveDirection: one of DriveDirection enum values (FORWARD, BACKWARD, STOPPED).
        """
        #logger.debug('Direction: {} {} {} {}'.format(self._left_motor.is_running, self._right_motor.is_running, self._left_motor.speed, self._right_motor.speed))
        if (not self._left_motor.is_running 
            or not self._right_motor.is_running 
            or self._left_motor.speed == 0
            or self._right_motor.speed == 0):
            direction = DriveDirection.STOPPED.name
        elif (self._left_motor.is_running 
              and self._right_motor.is_running 
              and self._left_motor.speed > 0 
              and self._right_motor.speed > 0):
            direction = DriveDirection.FORWARD.name
        elif (self._left_motor.is_running 
              and self._right_motor.is_running 
              and self._left_motor.speed < 0 
              and self._right_motor.speed < 0):
            direction = DriveDirection.BACKWARD.name

        #logger.debug('Direction: {}'.format(direction))
        return direction

    def get_turn_dir(self):
        """Gets the current turning direction based on steering position.

        Returns:
            TurnDirection: one of TurnDirection enum values (AHEAD, LEFT, RIGHT).
        """
        if self._steering_motor.position() < -self.STEERING_TOLERANCE:
            return TurnDirection.LEFT.name
        elif self._steering_motor.position() > self.STEERING_TOLERANCE:
            return TurnDirection.RIGHT.name
        else:
            return TurnDirection.AHEAD.name

    def get_position(self):
        """Gets the current position of both driving motors.

        Returns:
            dict: dictionary with left and right motor positions.
        """
        #logger.debug('Position: {} {}'.format(self._left_motor.position, self._right_motor.position))
        return self._left_motor.position
    
    def get_speed(self):
        """Gets the current speed of the left motor.

        Returns:
            int: speed of the left motor.
        """
        return self._left_motor.speed

    def set_speed(self, speed=DRIVING_SPEED):
        """Sets the speed of both driving motors.

        Args:
            speed (int, optional): speed. Defaults to DRIVING_SPEED.

        Returns:
            str: description of the action performed.
        """
        if self._left_motor.is_running and self._right_motor.is_running:
            logger.debug('Changing speed from {} to {}'.format(self._left_motor.speed, speed))
            self._left_motor.on(speed)
            self._right_motor.on(speed)
        return 'Setting speed to {}'.format(speed)
    
    def is_not_moving(self):
        """Checks if both driving motors are not running.

        Returns:
            bool: True if both motors are not running, False otherwise.
        """
        logger.debug('Left motor state: {}, Right motor state: {}'.format(self._left_motor.state, self._right_motor.state)) 
        return (self._left_motor.state == self._left_motor.STATE_STALLED or 
                self._right_motor.state == self._right_motor.STATE_STALLED)
        
    def calibrate(self, speed=STEERING_SPEED):
        """Calibrates the steering motor to find the center position.

        Returns:
            str: description of the action performed.
        """
        logger.debug('Calibrating steering motor')
        self.right()
        logger.debug('Steering motor stopped at position: {}'.format(self._steering_motor.position()))
        pos = abs(self._steering_motor.position())
        sleep(1)
        
        self.left()
        logger.debug('Steering motor stopped at position: {}'.format(self._steering_motor.position()))
        pos = (pos+abs(self._steering_motor.position()))/2
        logger.debug('Calculated position: {}'.format(pos))
        sleep(1)

        self._steering_motor.on_for_degrees(speed=speed, degrees=pos-self.steering_adjust) # center position is self.steering_adjust degrees to the left of the calculated position
        self._steering_motor.off()
        self._steering_motor.reset(); self._steering_motor.stop_action = 'hold'
        logger.debug('Steering motor center position: {}'.format(self._steering_motor.position()))
        
        self._left_motor.off()
        self._right_motor.off()
        self._left_motor.reset(); self._left_motor.stop_action = 'hold'
        self._right_motor.reset(); self._right_motor.stop_action = 'hold'; self._right_motor.polarity = 'inversed'
        logger.debug('Left motor position: {}, Right motor position: {}'.format(self._left_motor.position, self._right_motor.position))
        return 'Driving motors calibrated'
        
    def forward(self, speed=DRIVING_SPEED):
        """Makes the vehicle drive FORWARD at the specified speed.

        Args:
            speed (int, optional): speed. Defaults to DRIVING_SPEED.

        Returns:
            str: description of the action performed.
        """
        self._left_motor.on(speed*DriveDirection.FORWARD.value)
        self._right_motor.on(speed*DriveDirection.FORWARD.value)
        return 'Driving forward at speed {}'.format(speed*DriveDirection.FORWARD.value)
        
    def backward(self, speed=DRIVING_SPEED):
        """Makes the vehicle drive BACKWARD at the specified speed.

        Args:
            speed (int, optional): speed. Defaults to DRIVING_SPEED.

        Returns:
            str: description of the action performed.
        """
        self._left_motor.on(speed*DriveDirection.BACKWARD.value)
        self._right_motor.on(speed*DriveDirection.BACKWARD.value)
        return 'Driving backward at speed {}'.format(speed*DriveDirection.BACKWARD.value)
        
    def left(self, speed=STEERING_SPEED):
        """Makes the vehicle turn left by rotating the steering motor.

        Args:
            speed (int, optional): speed. Defaults to STEERING_SPEED.

        Returns:
            str: description of the action performed.
        """
        self._steering_motor.on(speed*TurnDirection.LEFT.value) #left
        self._steering_motor.wait_until_not_moving()
        self._steering_motor.off()
        return 'Turning left'
        
    def right(self, speed=STEERING_SPEED):
        """Makes the vehicle turn right by rotating the steering motor.

        Args:
            speed (int, optional): speed. Defaults to STEERING_SPEED.

        Returns:
            str: description of the action performed.
        """
        self._steering_motor.on(speed*TurnDirection.RIGHT.value) #right
        self._steering_motor.wait_until_not_moving()
        self._steering_motor.off()
        return 'Turning right'
                
    def ahead(self, speed=STEERING_SPEED):
        """Makes the vehicle steering straight ahead by rotating the steering motor to the straight ahead position.

        Returns:
            str: description of the action performed.
        """
        self._steering_motor.on_for_degrees(speed, degrees=(self.CENTER_POSITION-self.steering_adjust) - self._steering_motor.position())
        self._steering_motor.off()
        return 'Steering straight ahead'
       
    def stop(self):
        """Stops the vehicle by stopping both driving motors and centering the steering motor.

        Returns:
            str: description of the action performed.
        """
        logger.debug('Stopping drive')
        self._left_motor.off()
        self._right_motor.off()
        self._steering_motor.off()
        logger.debug('Drive stopped')
        return 'drive stopped'