import logging
import threading
from ev3dev2.sound import Sound
from time import sleep
from drive import DriveDirection

logger = logging.getLogger(__name__)

class Monitor:
    """Monitor class to continuously check the distance sensor and alert if an object is too close.
    """
    VEHICLE_LENGTH_FORWARD = 5  # cm
    VEHICLE_LENGTH_BACKWARD = 25  # cm
    TOLERANCE = 5  # cm
    ALERT_DISTANCE = 20  # cm
    
    def __init__(self, vehicle, sound=None):
        if sound:
            self._sound = sound
        else:
            self._sound = Sound()
            
        self._vehicle = vehicle
        self._sleep_time = 1
        logger.info('Monitor initialized')
    
    def __handle__(self):
        distance = 0
        ct = threading.current_thread()
        while getattr(ct, "do_run", True):
            status = self._vehicle.status()
            logger.debug('Status: ({}, {}, {}, {}, {}, {}, {}, {})'.
                format(
                    status.datetime, 
                    status.direction, 
                    status.turning,
                    status.speed, 
                    status.looking, 
                    status.distance, 
                    status.color, 
                    status.angle))

            try:
                sleep(self._sleep_time)
                if status.direction != DriveDirection.STOPPED.name:
                    self.check_distance(status.distance, status.direction, status.turning, status.looking)
                    self.check_color(status.color)
                    self.check_blocked(distance, status.distance, status.direction)
                elif self._sleep_time != 1:
                    self._sleep_time = 1  # reset sleep time when vehicle is stopped
                distance = status.distance
            except VehicleStoppedException as e:
                self._vehicle.stop()
                message = 'Cannot drive any further: {}'.format(e)
                logger.warning(message)
                #self._sound.speak(message)
                sleep(5)
                        
    def beep(self):
        """Makes a beep sound.

        Returns:
            str: 'Beep!'
        """
        self._sound.beep()
        return 'Beep!'
    
    def check_distance(self, distance, driving_direction, turning_direction, looking_direction):
        """Checks the distance sensor and returns the distance to the nearest object.

        Returns:
            str: distance to the nearest object.
        """
        logger.debug('Checking distance: {} cm, driving: {}, turning: {}, looking: {}'.format(distance, driving_direction, turning_direction, looking_direction))
        
        if distance < self.get_warning_dist(0, driving_direction):
            logger.error('Object detected too close: distance: {} warning distance {} driving direction'.format(distance, self.get_warning_dist(0, driving_direction), driving_direction))
            self.beep()
            raise VehicleStoppedException('Vehicle is too close to an object, needs to stop right here!')
        elif distance < self.get_warning_dist(self.ALERT_DISTANCE, driving_direction) and driving_direction == DriveDirection.FORWARD.name:
            logger.warning('Object detected within alert distance: {} cm'.format(distance))
            self._sleep_time = 0.1
            self._vehicle.set_speed(10)
            logger.debug('Alert! Object detected at {} cm '.format(distance))  
            return 'Alert! Object detected at {} cm'.format(distance)

        return 'Distance to nearest object: {} cm'.format(distance)
    
    def check_color(self, color):
        """Checks the color sensor and returns the detected color.

        Returns:
            str: detected color.
        """
        logger.debug('Checking color: {}'.format(color))
        #if color == 'Red':
            #logger.warning('Red color detected! Stopping vehicle.')
            #self._vehicle.stop()
            #self.beep()
            #raise VehicleStoppedException('Red color detected! Vehicle stopped.')
            
        return 'Detected color: {}'.format(color)

    def get_warning_dist(self, alert_distance, driving_direction):
        """Returns the warning distance threshold.

        Returns:
            int: warning distance threshold.
        """
        if driving_direction == DriveDirection.FORWARD.name:
            return self.VEHICLE_LENGTH_FORWARD + alert_distance + self.TOLERANCE
        elif driving_direction == DriveDirection.BACKWARD.name:
            return self.VEHICLE_LENGTH_BACKWARD + alert_distance + self.TOLERANCE
        else:
            # driving left or right or stopped
            return self.VEHICLE_LENGTH_FORWARD + alert_distance + self.TOLERANCE
    
    def check_blocked(self, distance, new_distance, direction):
        """Checks if the vehicle is blocked.

        Returns:
            str: alert message.
        """
        alert = None
        logger.debug('is_not_moving {} distance {} new_distance {}'.format(self._vehicle.is_not_moving(), distance, new_distance))
        if self._vehicle.is_not_moving() or distance == new_distance:
            raise VehicleStoppedException('Vehicle is blocked in {} direction'.format(direction))
            
        return alert
    
class VehicleStoppedException(Exception):
    """Custom exception to indicate that the vehicle has stopped due to an obstacle.
    """
    def __init__(self, message):
        super().__init__(message)
        self.message = message
        
