"""
Project: Flappy Ball Pro
Author: Demishka
Description: A polished Flappy Ball game using Python Turtle with smooth animation,
             circular pipes, background, sound effects, and scoring.
"""

import turtle
import random
import time
import winsound  # Windows only; remove or replace for Mac/Linux

# -----------------------------
# Screen setup
# -----------------------------
screen = turtle.Screen()
screen.title("Flappy Ball Pro")
screen.setup(width=500, height=700)
screen.bgcolor("skyblue")
screen.tracer(0)

# Optional: background image
# screen.bgpic("background.gif")  # uncomment if you have a gif

# -----------------------------
# Create the ball
# -----------------------------
ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(-100, 0)
ball.dy = 0

gravity = -0.2
flap_strength = 6

# -----------------------------
# Create pipes (as circles for fun)
# -----------------------------
pipes = []
pipe_speed = 3
pipe_gap = 200
pipe_radius = 20

def create_pipe(x_pos):
    """Create top and bottom circular pipes at x_pos."""
    pipe_top = turtle.Turtle()
    pipe_top.shape("circle")
    pipe_top.color("green")
    pipe_top.shapesize(stretch_wid=15, stretch_len=1)
    pipe_top.penup()
    pipe_top.goto(x_pos, random.randint(100, 250))
    
    pipe_bottom = turtle.Turtle()
    pipe_bottom.shape("circle")
    pipe_bottom.color("green")
    pipe_bottom.shapesize(stretch_wid=15, stretch_len=1)
    pipe_bottom.penup()
    pipe_bottom.goto(x_pos, pipe_top.ycor() - pipe_gap - 300)
    
    pipes.append((pipe_top, pipe_bottom))

# Initial pipes
for i in range(3):
    create_pipe(300 + i*250)

# -----------------------------
# Ball control
# -----------------------------
def flap():
    global ball
    ball.dy = flap_strength
    # Optional sound
    try:
        winsound.PlaySound("jump.wav", winsound.SND_ASYNC)
    except:
        pass  # skip sound if not found

screen.listen()
screen.onkeypress(flap, "space")

# -----------------------------
# Score display
# -----------------------------
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 300)
score_display.write(f"Score: {score}", align="center", font=("Arial", 24, "normal"))

# -----------------------------
# Countdown 3-2-1
# -----------------------------
countdown_display = turtle.Turtle()
countdown_display.hideturtle()
countdown_display.penup()
countdown_display.goto(0, 0)
for number in ["3", "2", "1"]:
    countdown_display.clear()
    countdown_display.write(number, align="center", font=("Arial", 60, "bold"))
    screen.update()
    time.sleep(1)
countdown_display.clear()

# -----------------------------
# Game loop
# -----------------------------
game_over = False

while not game_over:
    screen.update()
    
    # Apply gravity
    ball.dy += gravity
    ball.sety(ball.ycor() + ball.dy)
    
    # Move pipes
    for pipe_pair in pipes:
        top, bottom = pipe_pair
        top.setx(top.xcor() - pipe_speed)
        bottom.setx(bottom.xcor() - pipe_speed)
        
        # Collision with screen borders
        if ball.ycor() > 350 or ball.ycor() < -350:
            game_over = True
            try:
                winsound.PlaySound("hit.wav", winsound.SND_ASYNC)
            except:
                pass
        
        # Collision with pipes (approx circle collision)
        for pipe in [top, bottom]:
            distance = ball.distance(pipe)
            if distance < 25:  # approximate collision radius
                game_over = True
                try:
                    winsound.PlaySound("hit.wav", winsound.SND_ASYNC)
                except:
                    pass
        
        # Scoring
        if top.xcor() + 30 < ball.xcor() and not hasattr(top, "passed"):
            score += 1
            score_display.clear()
            score_display.write(f"Score: {score}", align="center", font=("Arial", 24, "normal"))
            top.passed = True
    
    # Recycle pipes
    for pipe_pair in pipes:
        top, bottom = pipe_pair
        if top.xcor() < -300:
            top.hideturtle()
            bottom.hideturtle()
            pipes.remove(pipe_pair)
            create_pipe(400)
    
    time.sleep(0.02)

# -----------------------------
# Game Over
# -----------------------------
game_over_display = turtle.Turtle()
game_over_display.hideturtle()
game_over_display.penup()
game_over_display.goto(0,0)
game_over_display.write(f"GAME OVER\nFinal Score: {score}", align="center", font=("Arial", 30, "bold"))

screen.mainloop()