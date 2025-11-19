from turtle import Screen, Turtle
import time
from paddles import Paddle
from ball import Ball
from scoreboard import Scoreboard

    # setting up the screen

screen = Screen()
screen.title("Pong Game")
screen.bgcolor("#4282aa")
screen.setup(width=800, height=600)
screen.tracer(0)

    # Creating a class for the two paddles

right_paddle = Paddle(position=(340, 0))
left_paddle = Paddle(position=(-340, 0))

        # giving the paddles their movement methods

screen.onkeypress(right_paddle.go_up, "Up")
screen.onkeypress(right_paddle.go_down, "Down")
screen.onkeypress(left_paddle.go_up, "w")
screen.onkeypress(left_paddle.go_down, "s")
screen.listen()

    # Creating a class for the ball

ball = Ball()

    # Setting up the scoreboard
scoreboard = Scoreboard()

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # si la bola pasa de estos límites se resetea y se suma un punto
    if ball.xcor() > 380 or ball.xcor() < -380:
        if ball.xcor() > 380:
            scoreboard.l_point()
        else:
            scoreboard.r_point()
        ball.reset_position()
    
    # si la bola toca los paddles se rebota
    if ball.ycor() > 230 or ball.ycor() < -280:
        ball.bounce_y()
    if ball.distance(right_paddle) < 50 and ball.xcor() > 320 or ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
    
    # Si alguien llega a 5 puntos se termina el juego
    if scoreboard.l_score == 5 or scoreboard.r_score == 5:
        game_is_on = False
        scoreboard.game_over()



screen.exitonclick()




