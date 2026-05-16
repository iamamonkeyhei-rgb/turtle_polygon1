#turtle polygon

import turtle

turtle.Screen().bgcolor("Orange")
turtle.setup(100,100)

p = turtle.Turtle()
s = 6
s_l = 70
angle = 360/s

for i in range(s):
    p.forward(s_l)
    p.right(angle)

turtle.done()