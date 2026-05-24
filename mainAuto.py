from codrone_edu.drone import *

drone = Drone()


def left_right(power, movetime):
    # -power is left, +power is right
    drone.set_roll(power)
    drone.move(movetime)



def forward_backward(power, movetime):
    drone.set_pitch(power)
    drone.move(movetime)
    drone.set_pitch(0)


def takeoff():
    drone.pair()
    print('Drone is about to take off')
    drone.takeoff()
    print('Drone is in the air')
    drone.hover(1.5)


def arcmove(power, movetime):
    drone.set_roll(0)
    drone.set_pitch(power)
    drone.move(movetime)
    drone.hover(1)


def through_key_hole():
    drone.hover(1)

    drone.set_pitch(50)
    drone.move(2)

try:
    takeoff()
    #move right
    left_right(40, 4)

    print("arc move")
    #forward through arcs
    arcmove(50, 5)
    #back
    arcmove(-50, 5)

    # print("removing balls")
    # left_right(-10, 1)
    # droneheight = drone.get_height("cm")
    # while droneheight > 38:  # while the height of the drone is greater to 50 centimeters
    #     drone.set_throttle(-10)
    #     drone.move(1)
    #     drone.hover(1)
    #     droneheight=drone.get_height("cm")
    # drone.hover(4)
    #
    # print("removed balls")

    print("keyhole")
    #move left
    left_right(-30, 4.1)
    drone.hover(1)
    # get to keyhole 1 height and go through
    # droneheight = drone.get_height("cm")
    # while droneheight < 212:  # while the height of the drone is less than or equal to 120 centimeters
    #     drone.set_throttle(30)
    #     drone.move(1)
    #     drone.hover(1)
    #     droneheight = drone.get_height("cm")
    drone.set_throttle(30)
    drone.move(4.6)
    drone.set_throttle(0)
    #get to keyhole
    forward_backward(50, 4.3)
    drone.hover(3)
    drone.set_throttle(-30)
    drone.move(1)
    drone.set_throttle(0)
    forward_backward(50, 2.4)
    left_right(30, 2)
    # forward_backward(15, 1.5)


    drone.land()
finally:
    try:
        drone.land()

    finally:
        drone.emergency_stop()

