import time
from codrone_edu.drone import Drone

import matplotlib.pyplot as plt


# def reset():
#     drone.set_pitch(0)
#     drone.set_throttle(0)
#     drone.set_roll(0)
#     drone.hover(0.5)
#
#
# def left_right(power, movetime):
#     # -power is left, +power is right
#     drone.set_roll(power)
#     drone.move(movetime)
#     reset()
#
#
# def forward_backward(power, movetime):
#     # +power is forward, -power is backwards
#     drone.set_pitch(power)
#     drone.move(movetime)
#     reset()
#
#
# def up_down(power, movetime):
#     # positive power is up, negative power is down
#     drone.set_throttle(power)
#     drone.move(movetime)
#     reset()
#
#
# # def fix_position(drone, planned_pos, iteration):
# #     temp_x = 1
# #     temp_y = 2
# #
# #     plus_x = planned_pos(iteration[temp_x]) +20 / 10
# #     plus_y = planned_pos(iteration[temp_y]) + planned_pos(iteration[temp_y]) / 10
# #
# #     minus_x = planned_pos(iteration[temp_x]) - planned_pos(iteration[temp_x]) / 10
# #     minus_y = planned_pos(iteration[temp_y]) - planned_pos(iteration[temp_y]) / 10
# #
# #     temp_data = drone.get_position_data()
# #     if (temp_data[temp_x] > plus_x or temp_data[temp_x] < minus_x or temp_data[temp_y] > plus_y or temp_data[
# #         temp_y] < minus_y):
# #         drone.send_absolute_position(x[iteration] / 100, y[iteration] / 100, z[iteration] / 100, 1, 0, 0)
# #
#
def getPosition(drone, actual_positioning):
    data = drone.get_position_data()
    actual_positioning.append([data[1] * 100, data[2] * 100, data[3] * 100])
    return actual_positioning
#
#
# def getHeight(drone):
#     drone.reset_move(2)
#
#     #get values
#     drone.hover(1)
#     bottom_range = drone.get_bottom_range("cm")
#     height = drone.get_height("cm")
#     get_z = drone.get_pos_z("cm")
#     my_height = []
#
#     # if all three functions return garbage values, recalculate values
#     while bottom_range >= 900 and height >= 900 and get_z >= 900:
#         print("measuring again", bottom_range, height, get_z)
#         drone.hover(1)
#         bottom_range = drone.get_bottom_range("cm")
#         height = drone.get_height("cm")
#         get_z = drone.get_pos_z("cm")
#
#     # add non-garbage values to list
#     if bottom_range < 900 and bottom_range != 0.0:
#         my_height.append(bottom_range)
#     if height < 900 and height != 0.0:
#         my_height.append(height)
#     if get_z < 900 and get_z != 0.0:
#         my_height.append(get_z)
#
#     #take average of all non-garbage values
#     final_height = sum(my_height) / len(my_height)
#
#     return final_height
#
#
# def go_to_height(drone, target_height):
#     # get the drones current height and set a range for the drone target height.
#     height = getHeight(drone)
#     min_height = target_height - 10
#     max_height = target_height + 10
#     counter = 0
#
#     # while drone is not within acceptable range
#     while height > max_height or height < min_height:
#         # if drone is too high, move down
#         if height > max_height:
#             drone.set_throttle(-30)
#             drone.move(1)
#             drone.set_throttle(0)
#
#         # if drone is too low, move up
#         elif height < min_height:
#             drone.set_throttle(30)
#             drone.move(1)
#             drone.set_throttle(0)
#
#         # check if drone has taken too many attempts to get to right height
#         counter += 1
#         if counter > 5:
#             break
#
#         # update height
#         height = getHeight(drone)
#


def plotting(planned_position, actual_positions):
    max_x_cm = 1000
    max_y_cm = 1000
    ax = plt.axes(projection='3d')
    plt.xlim(-1*max_x_cm, max_x_cm)
    plt.ylim(-1*max_y_cm, max_y_cm)

    actual_x = []
    actual_y = []
    actual_z = []

    planned_x = []
    planned_y = []
    planned_z = []

    for p in actual_positions:
        print(p)
        actual_x.append(p[0])
        actual_y.append(p[1])
        actual_z.append(p[2])
    for p in planned_position:
        print(p)
        planned_x.append(p[0])
        planned_y.append(p[1])
        planned_z.append(p[2])

    print("*" * 50)
    for p in planned_position:
        print(p)

    ax.plot(actual_x, actual_y, actual_z, color='red')
    ax.plot(planned_x, planned_y, planned_z, color='green')
    ax.scatter3D(planned_x, planned_y, planned_z)
    plt.xlabel("X - axis")
    plt.xlabel("Y - axis")
    plt.title("Random movement")
    plt.show()


def carry_out_instructions(drone, actual_position, x, y, z, field_side,timings):
    print("start")
    for iteration in range(2, len(x) - 1):

    #     if x[iteration-1]<0:
    #         temp_x =x [iteration-1]*-1
    #     else:
    #         temp_x=x[iteration-1]
    #     if y[iteration - 1] < 0 :
    #         temp_y = y[iteration - 1] * -1
    #     else:
    #         temp_y = y[iteration - 1]
    #     if z[iteration - 1] < 0 :
    #         temp_z = z[iteration - 1] * -1
    #     else:
    #         temp_z = z[iteration-1]
    #
    #     x_distance = x[iteration] - temp_x
    #     y_distance = y[iteration] - temp_y
    #     z_distance = z[iteration] - temp_z
    #
    #     if (x_distance<0):
    #         x_distance *= -1
    #
    #     if (y_distance < 0):
    #         y_distance *= -1
    #
    #     if (z_distance < 0):
    #         z_distance *= -1
    #
    #     time=((x_distance+y_distance+z_distance)/100)+3
        if field_side == "right":
           drone.send_fixed_absolute_position(x[iteration] / 100, y[iteration] / 100, z[iteration] / 100, 0.75, 0, 0)
        elif field_side == "left":
            drone.send_fixed_absolute_position(x[iteration] / 100, -1*(y[iteration] / 100), z[iteration] / 100, 1, 0, 0)
        time.sleep(time_list[iteration])
        print("completed")


        # fix_position(drone, planned_position, iteration)
        actual_position=(getPosition(drone, actual_position))
        print("end")
        print(actual_position)

    return actual_position







side = "right"

planned_pos = []

# # forwards/backwards
# x = [0,0,0,56,0,56,56,230,230,59,59,10,10,180,381,380,380]
#
# #left/right
# y = [0,0,95,163,95,162,196,196,196,196,165,100,60,65,65,88,88]
#
# #up/down
# z = [0,100,75,40,40,40,100,100,100,100,50,50,100,240,175,125,0]

# 1 inch: 2.54
# 2 inch: 5.08
# 3 inch: 7.62




X=[0,0,0,60,0,60,55,230,130,130,305,305] #12 points
Y=[0,0,96,145,80,140,150,150,160,15,23,75] #12 points
Z=[0,100,100,75,60,60,100,100,110,225,195,0] #12 points

time_list=[0,0,3,4,3,4,4,6,6,10,8,6,0]

planned_pos = zip(X, Y, Z)

actual_pos = []
actual_pos.append([0, 0, 0])

drone = Drone()
drone.pair()
try:
    start = time.time()
    drone.takeoff()
    drone.set_trim(0, 0)

    actual_pos = getPosition(drone, actual_pos)
    actual_pos = carry_out_instructions(drone, actual_pos, X, Y, Z, side,time_list)
    drone.land()
    end = time.time()
    print(end-start-3)
    exit(0)
    # if(side=="left"):
    #     for i in range(0,planned_pos[x]):
    #         planned_pos[x[i]]*=-1
    #
    # for b in range(0,planned_pos[Y]):
    #      planned_pos[Y[b]]*=-1
    #
    #     for l in range(0,planned_pos[z]):
    #         planned_pos[z[l]]*=-1


    plotting(planned_pos, actual_pos)

finally:
    try:
        drone.land()
        exit(0)
    finally:
        drone.emergency_stop()
