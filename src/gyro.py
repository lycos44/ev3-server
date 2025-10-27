from ev3dev2.sensor import INPUT_2
from ev3dev2.sensor.lego import GyroSensor
import logging

logger = logging.getLogger(__name__)

class Gyro:
    """Gyro sensor to measure the angle of rotation.
    """
    def __init__(self, gs=None):
        if gs:
            self._gs = gs
        else:
            self._gs = GyroSensor(INPUT_2); self._gs.mode = 'GYRO-ANG'
        logger.info('Gyro sensor initialized')
        
    def get_angle(self):
        """Gets the current angle in degrees.

        Returns:
            int: angle in degrees.
        """
        angle = self._gs.angle
        #logger.debug('Gyro angle: {} degrees'.format(angle))
        return angle
