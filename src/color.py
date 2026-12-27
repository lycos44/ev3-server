from ev3dev2.sensor import INPUT_3
from ev3dev2.sensor.lego import ColorSensor
import logging

logger = logging.getLogger(__name__)

class Color:
    """Color sensor to detect the color of the surface.
    """
    def __init__(self, cs=None):
        if cs:
            self._cs = cs
        else:
            try:
                self._cs = ColorSensor(INPUT_3)
            except Exception as e:
                logger.error('Error occurred while initializing color sensor: {}'.format(e))
                self._cs = None
                return
        
        self._cs.mode = 'COL-COLOR'
        self._cs.calibrate_white()
        logger.info('Color sensor initialized')
        
    def get_color(self):
        """Gets the current color name.

        Returns:
            str: color name.
        """
        if not self._cs:
            #logger.error('Color sensor not initialized')
            return 'unknown'
        color = self._cs.color_name
        return color
