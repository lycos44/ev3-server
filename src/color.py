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
            self._cs = ColorSensor(INPUT_3); self._cs.mode = 'COL-COLOR'
        
        self._cs.calibrate_white()
        logger.info('Color sensor initialized')
        
    def get_color(self):
        """Gets the current color name.

        Returns:
            str: color name.
        """
        color = self._cs.color_name
        #logger.debug('Color: {}'.format(self._cs.color_name))
        return color
