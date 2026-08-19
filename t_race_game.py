from turtle import Turtle, Screen
import random

is_game_on = False
screen = Screen()
user_bet = screen.textinput("Make your bet \n", "Who do you think will win ? choose color")

screen = Screen()
participants = []
colorss = ["red", "blue", "green", "purple", "brown","pink"]
y_cords = [-100, -200, 0 , 100, 200, 300]
dist_calc = []

for i in range(0,6):
    new_t = Turtle()
    new_t.shape("turtle")
    new_t.color(colorss[i])
    new_t.penup()
    new_t.goto(-250, y_cords[i])
    participants.append(new_t)

if user_bet != "":
    is_game_on = True

while is_game_on:
    for tur in participants:
        if tur.xcor() > 230:
            is_game_on = False
            print(f"{tur.pencolor()} is the winner!")
            if user_bet in tur.color():
                screen.textinput("Results :", "You win !")
            else:
                print("Results : You Lose ! the winner is :", tur.pencolor())
            

        rand_dist = random.randint(0, 10)
        tur.forward(rand_dist)
    
       
screen.exitonclick()

