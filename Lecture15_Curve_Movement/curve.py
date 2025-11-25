import turtle
import random


def stop():
    turtle.bye()


def prepare_turtle_canvas():
    turtle.setup(1024, 768)
    turtle.bgcolor(0.2, 0.2, 0.2)
    turtle.penup()
    turtle.hideturtle()
    turtle.shape('arrow')
    turtle.shapesize(2)
    turtle.pensize(5)
    turtle.color(1, 0, 0)
    turtle.speed(100)
    turtle.goto(-500, 0)
    turtle.pendown()
    turtle.goto(480, 0)
    turtle.stamp()
    turtle.penup()
    turtle.goto(0, -360)
    turtle.pendown()
    turtle.goto(0, 360)
    turtle.setheading(90)
    turtle.stamp()
    turtle.penup()
    turtle.home()

    turtle.shape('circle')
    turtle.pensize(1)
    turtle.color(0, 0, 0)
    turtle.speed(50)

    turtle.onkey(stop, 'Escape')
    turtle.listen()



def draw_big_point(p):
    turtle.goto(p)
    turtle.color(0.8, 0.9, 0)
    turtle.dot(15)
    turtle.write('     '+str(p))


def draw_point(p):
    turtle.goto(p)
    turtle.dot(5, random.random(), random.random(), random.random())




def draw_curve_3_points(p1, p2, p3):
    # fill here

    # draw_big_point(p1)
    #
    # # t1 = 2t
    # # t2 = 2t - 1
    #
    # for i in range(0,200,2):
    #     t1 = i/100
    #     Ax = (1-t1) * p1[0] + t1 * p2[0]
    #     Ay  = (1-t1) * p1[1] + t1 * p2[1]
    #
    #     draw_point((Ax,Ay))
    # draw_big_point(p2)
    # draw_big_point(p3)
    #
    # for i in range(-100,100,2):
    #     t1 = i /100
    #     Bx = (1 - t1) * p2[0] + t1 * p3[0]
    #     By = (1 - t1) * p2[1] + t1 * p3[1]
    #     draw_point((Bx,By))

    draw_big_point(p1)
    draw_big_point(p2)
    draw_big_point(p3)

    x1, y1 = p1
    x2,y2 = p2
    x3,y3 = p3

    for i in range(0,100,2):
        t = i /100
        x = (2 * t ** 2 - 3 * t + 1) * x1 + (-4 * t ** 2 + 4 * t) * x2 + (2 * t **2 - t)* x3
        y = (2 * t ** 2 -3 * t + 1) * y1 + (-4 * t ** 2 + 4 * t) * y2 + (2 * t ** 2 - t) * y3
        draw_point((x,y))

    draw_point(p3)

    #

def draw_curve_4_points(p1, p2, p3, p4):
    draw_big_point(p1)
    draw_big_point(p2)
    draw_big_point(p3)
    draw_big_point(p4)

    # draw p1-p2
    for i in range(0, 50, 2):
        t = i / 100
        x = (2*t**2-3*t+1)*p1[0]+(-4*t**2+4*t)*p2[0]+(2*t**2-t)*p3[0]
        y = (2*t**2-3*t+1)*p1[1]+(-4*t**2+4*t)*p2[1]+(2*t**2-t)*p3[1]
        draw_point((x, y))
    draw_point(p2)

    # draw p2-p3
    for i in range(0, 100, 2):
        t = i / 100
        x = ((-t**3 + 2*t**2 - t)*p1[0] + (3*t**3 - 5*t**2 + 2)*p2[0] + (-3*t**3 + 4*t**2 + t)*p3[0] + (t**3 - t**2)*p4[0])/2
        y = ((-t**3 + 2*t**2 - t)*p1[1] + (3*t**3 - 5*t**2 + 2)*p2[1] + (-3*t**3 + 4*t**2 + t)*p3[1] + (t**3 - t**2)*p4[1])/2
        draw_point((x, y))
    draw_point(p3)

    # draw p3-p4
    for i in range(50, 100, 2):
        t = i / 100
        x = (2*t**2-3*t+1)*p2[0]+(-4*t**2+4*t)*p3[0]+(2*t**2-t)*p4[0]
        y = (2*t**2-3*t+1)*p2[1]+(-4*t**2+4*t)*p3[1]+(2*t**2-t)*p4[1]
        draw_point((x, y))
    draw_point(p4)

def mix_two_lines():

    a1 = -94, 223
    a2 = -158, -54
    b1 = 154, -205
    b2 = 131, 293

    draw_big_point(a1)
    draw_big_point(a2)

    draw_big_point(b1)
    draw_big_point(b2)
    for i in range(0,100,2):
        t = i / 100

        Ax = (1-t) * a1[0] + t*a2[0]
        Ay = (1-t) * a1[1] + t*a2[1]
        Bx = (1 - t) * b1[0] + t * b2[0]
        By = (1 - t) * b1[1] + t * b2[1]

        # a상의 t점과 b상의 t점을 1-t:t 의 비율로 계산한 점을 그려보라
        x = (1-t) * Ax + t*Bx
        y = (1-t) * Ay + t*By

        draw_point((Ax, Ay))
        draw_point((Bx, By))
        draw_point((x, y))






prepare_turtle_canvas()

p1 = -350,-100
p2 = -50, 100
p3 = 150,-100
p4 = (350,300)

# draw_curve_3_points(p1,p2,p3)
# draw_curve_3_points(p2,p3,p1)
draw_curve_3_points(p2,p3,(350,300))


draw_curve_4_points(p1,p2,p3,p4)
# mix_two_lines()

turtle.done()