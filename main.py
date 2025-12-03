import turtle
import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from score_board import ScoreBoard

speed = 0.07
game_on = True
screen = Screen()


def setup():
    setup_screen()
    setup_objects()
    screen_listeners_set()


def setup_screen():
    global screen
    screen.setup(width=800, height=600)
    screen.bgcolor("black")
    screen.title("Ping Pong Game")
    screen.tracer(0)


def setup_objects():
    global r_paddle
    r_paddle = Paddle((350, 0))
    global l_paddle
    l_paddle = Paddle((-350, 0))
    global ball
    ball = Ball()
    global scores
    scores = ScoreBoard()


def screen_listeners_set():
    global screen
    screen.listen()
    screen.onkey(r_paddle.go_up, 'Up')
    screen.onkey(r_paddle.go_down, 'Down')
    screen.onkey(l_paddle.go_up, 'w')
    screen.onkey(l_paddle.go_down, 's')
    screen.onkey(space, 'space')


def space():
    global game_on
    game_on = not game_on
    gameplay()


def gameplay():
    global speed
    while game_on:
        screen.update()
        time.sleep(ball.move_speed)
        ball.move()

        if ball.ycor() >= 280 or ball.ycor() <= -280:
            ball.bounce_y()

        if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (
                ball.distance(l_paddle) < 50 and ball.xcor() < -320):

            ball.bounce_x()

        if ball.xcor() > 380:
            ball.reset_position()
            scores.l_point()

        if ball.xcor() < -380:
            ball.reset_position()
            scores.r_point()


setup()
gameplay()
screen.exitonclick()
