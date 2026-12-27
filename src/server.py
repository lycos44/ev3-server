#!/usr/bin/env python3
import logging
from logging.handlers import TimedRotatingFileHandler
from rpc import RPCServer
from vehicle import Vehicle, VehicleController

logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(module)s - %(levelname)s - %(funcName)s : %(lineno)d - %(message)s',
                    handlers=[TimedRotatingFileHandler("../logs/ev3-server.log", when="midnight", interval=1, backupCount=7),
                              logging.StreamHandler()])

# create logger
logger = logging.getLogger('ev3-server')

def main():
    server = RPCServer()
    vehicle = Vehicle()
    vehicle.calibrate()
    vehicle_controller = VehicleController(vehicle)
    
    server.registerInstance(vehicle_controller)

    server.run()
    logger.info('Server is shutting down...')
    vehicle.close()

if __name__ == '__main__':
    main()  
