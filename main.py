import random
import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

cars = []

player = Player()

game_is_on = True

screen.listen()
screen.onkey(key="Up", fun=player.move)

while game_is_on:
    time.sleep(0.1)

    if random.randint(1, 5) == 1:
        new_car = CarManager()
        cars.append(new_car)

    for car in cars[:]:
        if car.xcor() < -320:
            cars.remove(car)

        else:
            car.move()

    screen.update()

screen.exitonclick()