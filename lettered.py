from codrone_edu.drone import Drone

drone = Drone()
drone.pair()
drone.takeoff()
drone.hover(2)
seconds = 0


def forward():
    # pitch
    print('Drone is pitching forward')


def turn_left():
    # yaw
    print('Drone is turning left')


while drone.get_height("cm") <= 130:  # while the height of the drone is less than or equal to 120 centimeters
    drone.set_throttle(20)
    drone.move(1)

drone.hover(1)

drone.set_pitch(50)
drone.move(2)

drone.hover(1)
drone.land()





