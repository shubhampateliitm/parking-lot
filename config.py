import os

class Config:
    # Base directory for the application
    # When running locally, this will be the directory where config.py is located.
    # When running in Docker, this will be the WORKDIR set in the Dockerfile.
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    DATABASE_NAME = 'parking_lot.db'
    
    SQLALCHEMY_DATABASE_URI = f'sqlite:////app/data/{DATABASE_NAME}' if os.environ.get('DOCKER_ENV') else f'sqlite:///{os.path.join(BASE_DIR, DATABASE_NAME)}'

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    HOURLY_RATES = {
        'Car': 5.0,
        'Truck': 10.0,
        'Bike': 3.0,
        'Compact': 5.0, # Assuming Compact spots are for Cars
        'Large': 10.0, # Assuming Large spots are for Trucks
        'MotorCycleSpot': 3.0 # Assuming MotorCycle spots are for Bikes
    }