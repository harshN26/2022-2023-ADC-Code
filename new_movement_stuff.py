import time
from codrone_edu.drone import Drone

import matplotlib.pyplot as plt




max_x_cm = 200
max_y_cm = 200
ax=plt.axes(projection='3d')
plt.xlim(-1*max_x_cm, max_x_cm)
plt.ylim(-1*max_y_cm,max_y_cm)

planned_pos=[]
x=[0,0,100,200,200]
y=[0,0,-100,-100,-100]
z=[0,100,100,100,0]
X=[]
Y=[]
Z=[]
planned_pos=zip(x,y,z)
print(planned_pos)

actual_pos=[]
actual_pos.append([0,0,0])
drone = Drone()
drone.pair()
drone.takeoff()
drone.set_trim(0, 0)

data = drone.get_position_data()
actual_pos.append([data[1]*100, data[2]*100, data[3]*100])

for i in range(2,len(x)-1):
    drone.send_absolute_position(x[i]/100,y[i]/100,z[i]/100,1,0,0)
    time.sleep(3)
    data = drone.get_position_data()
    actual_pos.append([data[1]*100, data[2]*100, data[3]*100])


    drone.land()
    data = drone.get_position_data()
    actual_pos.append([data[1]*100, data[2]*100, data[3]*100])


for p in actual_pos:
    print(p)
    X.append(p[0])
    Y.append(p[1])
    Z.append(p[2])
    print("*"*50)
for p in planned_pos:
    print(p)
ax.plot(X,Y,Z,color='red')
ax.plot(x,y,z,color='green')
ax.scatter3D(x,y,z)

plt.title("Random movement")
plt.show()