import datetime

class Status:
    """Status class to represent the current status of the vehicle.
    """
    def __init__(self, direction, turning, speed, looking, distance, position, color, angle):
        self.datetime = datetime.datetime.now().isoformat()
        self.direction = direction
        self.turning = turning
        self.speed = speed
        self.looking = looking
        self.distance = distance
        self.position = position
        self.color = color
        self.angle = angle
        '''
        logger.debug('Status created: {} - ({} {} {} {} {} {} {})'.
                    format(
                        self.datetime, 
                        self.direction, 
                        self.turning,
                        self.speed, 
                        self.looking, 
                        self.distance, 
                        self.position,
                        self.color, 
                        self.angle))
        '''