from codrone_edu.drone import *
import time
drone = Drone()
drone.reset_sensor()
drone.pair()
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

































drone.takeoff()
go_to_height(drone, 220)

drone.set_pitch(30)
drone.move(2)
go_to_height(drone,183)
drone.land()
