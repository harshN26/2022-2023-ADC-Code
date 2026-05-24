from codrone_edu.drone import Drone

drone = Drone()
drone.pair()
drone.takeoff()

height = drone.get_height("cm")
drone.hover(1)
while height < 100:
    drone.set_throttle(50)
    drone.move(1)
    height = drone.get_height("cm")
    drone.hover(1)

speed = 50
for x in range(20):
    drone.set_throttle(-speed)
    drone.move(3)
    speed *= -1
    drone.hover(1)
    print(x/2)


drone.land()