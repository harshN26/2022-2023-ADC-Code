from codrone_edu.drone import *


drone = Drone()




def left_right(power, movetime):
    # -power is left, +power is right
    drone.set_roll(power)
    drone.move(movetime)
    drone.set_roll(0)
    drone.hover(1)


def forward_backward(power, movetime):
    drone.set_pitch(power)
    drone.move(movetime)
    drone.set_pitch(0)
    drone.hover(1)


def takeoff():
    drone.pair()
    print('Drone is about to take off')
    drone.takeoff()
    print('Drone is in the air')
    drone.hover(1.5)


def arcmove(power, movetime):
    drone.set_pitch(power)
    drone.move(movetime)
    drone.set_pitch(0)
    drone.hover(1)


def through_key_hole():
    drone.hover(1)
    forward_backward(50, 2)


def reset():
    drone.set_pitch(0)
    drone.set_throttle(0)
    drone.set_roll(0)
    drone.hover(1)


try:
    takeoff()
    #move right
    left_right(-40, 3)


    print("arc move")
    #forward through arcs
    arcmove(50, 5)
    reset()
    #back
    arcmove(-50, 5)
    reset()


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
    #move right
    left_right(31, 4.6)
    # get to keyhole 1 height and go through
    # droneheight = drone.get_height("cm")
    # while droneheight < 212:  # while the height of the drone is less than or equal to 120 centimeters
    #     drone.set_throttle(30)
    #     drone.move(1)
    #     drone.hover(1)
    #     droneheight = drone.get_height("cm")
    reset()
    drone.set_throttle(30)
    drone.move(4.65)
    drone.set_throttle(0)
    #get to keyhole
    forward_backward(50, 4.2)
    reset()
    drone.set_throttle(-30)
    drone.move(1)
    reset()
    forward_backward(30,1)
    # height=drone.get_height()
    # while(height<=1.45 and height>=1.3):
    #     forward_backward(20, 0.2)
    #     height=drone.get_height()
    #
    # height = drone.get_height()
    # reset()
    # while (height>= 1.55 and height <= 1.44):
    #     left_right(-20, 0.2)
    #     height = drone.get_height()


    # drone.set_throttle(-30)
    # drone.move(1)
    # drone.set_throttle(0)

    forward_backward(50, 1.3)
    reset()
    left_right(-30, 1.3)
    reset()

    drone.land()
finally:
    try:
        drone.land()


    finally:
        drone.emergency_stop()


