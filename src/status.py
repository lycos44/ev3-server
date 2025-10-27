import datetime

class Status:
    """Status class to represent the current status of the vehicle.
    """
    def __init__(self, direction, speed, looking, distance, color, angle):
        self.datetime = datetime.datetime.now().isoformat()
        self.direction = direction
        self.speed = speed
        self.looking = looking
        self.distance = distance
        self.color = color
        self.angle = angle
        '''
        logger.debug('Status created: {} - ({} {} {} {} {} {})'.
                    format(
                        self.datetime, 
                        self.direction, 
                        self.speed, 
                        self.looking, 
                        self.distance, 
                        self.color, 
                        self.angle))
        '''