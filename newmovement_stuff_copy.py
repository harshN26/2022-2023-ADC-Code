import time
from codrone_edu.drone import Drone

import matplotlib.pyplot as plt




def plotting(planned_position, actual_position,X,Y,Z,x,y,z):


    ax.plot(X, Y, Z, color='red')
    ax.plot(x, y, z, color='green')
    ax.scatter3D(x, y, z)

    plt.title("Flight Plot")
    plt.show()
    exit(0)



max_x_cm = 200
max_y_cm = 200
ax = plt.axes(projection='3d')
plt.xlim(-1 * max_x_cm, max_x_cm)
plt.ylim(-1 * max_y_cm, max_y_cm)

planned_pos = []
x = [0,0,0,55,0,55,55,240.51,165,175,385,380,380]
y = [0,0,96,160.47,96,160.47,195.9,195.97,195.97,45.1,45.1,122.34,122.34]
z = [0,100,75,40,40,40,100,100,100,220,185,145,0]

planned_pos = zip(x, y, z)

actual_pos = []
X=[0,0,0,56,0,54,58,241.51,163,179,383,382,381]
Y=[0,0,95,161.47,95,161.47,196.9,194.97,196.97,48.1,44.1,121.34,123.34]
Z=[0,99,76,43,39,41,98,101,100,219,184,145,0]

actual_pos=zip(X,Y,Z)




plotting(planned_pos, actual_pos,X,Y,Z,x,y,z)
