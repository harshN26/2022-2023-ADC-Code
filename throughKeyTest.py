from codrone_edu.drone import *
import time
drone = Drone()


def reset():
    drone.set_pitch(0)
    drone.set_throttle(0)
    drone.set_roll(0)
    drone.hover(0.5)


def left_right(power, movetime):
    # -power is left, +power is right
    drone.set_roll(power)
    drone.move(movetime)
    reset()


def forward_backward(power, movetime):
    # +power is forward, -power is backwards
    drone.set_pitch(power)
    drone.move(movetime)
    reset()


def up_down(power, movetime):
    # positive power is up, negative power is down
    drone.set_throttle(power)
    drone.move(movetime)
    reset()


def takeoff():
    drone.pair()
    print("Drone is about to take off")
    start_time = time.time()
    drone.takeoff()
    print('Drone is in the air')
    drone.hover(0.5)
    return start_time


def through_key_holes():
    forward_backward(50, 1.5)
    print("key hole 1 passed\ngoing to keyhole 2")
    up_down(-50, 0.75)
    reset()
    print("reached keyhole 2")
    forward_backward(50, 0.5)
    reset()


def getHeight(drone):

    drone.reset_move(2)

    drone.hover(1)
    bottom_range = drone.get_bottom_range("cm")
    height = drone.get_height("cm")
    get_z = drone.get_pos_z("cm")
    my_height=[]
    while(bottom_range>=900 and height>=900 and get_z>=900):
        print("measuring again",bottom_range,height,get_z)
        drone.hover(1)
        bottom_range = drone.get_bottom_range("cm")
        height = drone.get_height("cm")
        get_z = drone.get_pos_z("cm")

    if bottom_range <900 and bottom_range != 0.0:
        my_height.append(bottom_range)
    if height <900 and height != 0.0:
        my_height.append(height)
    if get_z <900 and get_z != 0.0:
        my_height.append(get_z)

    print(my_height)
    final_height = sum(my_height)/len(my_height)
    print("final height: {}".format(final_height))
    print("{} cm from bottom_range".format(bottom_range))
    print("{} cm from get_height".format(height))
    print("{} cm from get_z".format(get_z))



    return final_height


def go_to_height(drone,target_height):
    height=getHeight(drone)
    min_height = target_height -15
    max_height = target_height+15
    print(height,min_height,max_height)
    counter =0
    while(height>max_height or height <min_height ):
        print(height, min_height, max_height)
        if height > max_height:
            drone.set_throttle(-30)
            drone.move(2)
            drone.set_throttle(0)
        elif height < min_height:
            drone.set_throttle(30)
            drone.move(2)
            drone.set_throttle(0)
        counter += 1
        print(counter)
        if counter > 5:
            print('attempted 10 times')
            break
        height = getHeight(drone)
    print('achieved')



def box_landing():
    reset()

    forward_backward(50, 1)
    go_to_height(drone, 100)
    height = getHeight(drone)
    print(height)
    if height > 1500:
        print("failed to find big box\nheight: {}\nlanding on blackout floor".format(height))

    elif height <= 100:
        repetitions = 0
        smallbox = False
        print("over large box :)\n height: {}\ntrying small box".format(height))
        left_right(-30, 0.5)
        height = getHeight(drone)
        print("Try: {}\t Height: {}".format(repetitions, height))
        while height > 160 and repetitions < 3:
            left_right(-30, 0.5)
            repetitions += 1
            height = getHeight(drone)

        if smallbox == False:
            print("not over small box\nreturning to big box for some points\nheight: {}".format(height))
            while repetitions > 0:
                left_right(30, 0.5)
                repetitions -= 1
            left_right(30, 0.5)

    print("drone is landing")




try:
    takeoff()
    up_down(32, 4.5)
    through_key_holes()
finally:
    drone.land()
