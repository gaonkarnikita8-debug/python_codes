# import colorgram
# rgb_colors = []
# colors = colorgram.extract("image_1.jpg", 20)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     rgb_colors.append(new_color)
# print(rgb_colors)
import turtle as t
import random

t.colormode(255)
screen = t.Screen()
titu = t.Turtle()
t.speed(10)
titu.penup()
titu.hideturtle()
color_list = [(233, 225, 93), (120, 175, 206), (210, 158, 105), (216, 133, 176), (221, 65, 131), (201, 6, 71), (48, 103, 156), (182, 80, 30), (130, 186, 158), (233, 166, 195), (39, 187, 116), (193, 165, 19), (12, 22, 57), (190, 39, 115), (22, 25, 162), (231, 223, 4)]

titu.setheading(225)
titu.forward(300)
titu.setheading(0)


def dot_moves():
    for dots in range(1, 101):
        titu.dot(20, random.choice(color_list))
        titu.forward(40)

        if dots % 10 == 0:
            titu.left(90)
            titu.forward(40)
            titu.left(90)
            titu.forward(400)
            titu.right(180)

dot_moves()
screen.exitonclick()