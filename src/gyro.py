from ev3dev2.sensor import INPUT_2
from ev3dev2.sensor.lego import GyroSensor
import logging

logger = logging.getLogger(__name__)

class Gyro:
    """Gyro sensor to measure the angle of rotation.
    """
    def __init__(self):
        self._gy = GyroSensor(INPUT_2); self._gy.mode = 'GYRO-ANG'
        logger.info('Gyro sensor initialized')
        
    def get(self):
        """Gets the current angle in degrees.

        Returns:
            int: angle in degrees.
        """
        angle = self._gy.value()
        #logger.debug('Gyro angle: {} degrees'.format(angle))
        return angle
