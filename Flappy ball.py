import turtle
import random


# Screen setup

screen = turtle.Screen()
screen.title("Flappy Ball")
screen.setup(width=500, height=700)
screen.bgcolor("skyblue")
screen.tracer(0)

# Ball setup

ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(-100, 0)
ball.dy = 0  # vertical velocity

gravity = -0.25
flap_strength = 6
ball_radius = 10  # for collision detection


# Pipes setup
pipes = []
pipe_speed = 3
pipe_gap = 200
pipe_width = 30
pipe_height = 300  

def create_pipe(x_pos):
    top_pipe = turtle.Turtle()
    top_pipe.shape("square")
    top_pipe.color("green")
    top_pipe.shapesize(stretch_wid=15, stretch_len=3)
    top_pipe.penup()
    top_pipe.goto(x_pos, random.randint(100, 250))

    bottom_pipe = turtle.Turtle()
    bottom_pipe.shape("square")
    bottom_pipe.color("green")
    bottom_pipe.shapesize(stretch_wid=15, stretch_len=3)
    bottom_pipe.penup()
    bottom_pipe.goto(x_pos, top_pipe.ycor() - pipe_gap - 300)

    pipes.append((top_pipe, bottom_pipe))

for i in range(3):
    create_pipe(300 + i*250)


# Score setup
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 300)
score_display.write(f"Score: {score}", align="center", font=("Arial", 24, "normal"))


# Countdown 3-2-1
countdown_display = turtle.Turtle()
countdown_display.hideturtle()
countdown_display.penup()
countdown_display.goto(0,0)

for number in ["3", "2", "1"]:
    countdown_display.clear()
    countdown_display.write(number, align="center", font=("Arial", 60, "bold"))
    screen.update()
    turtle.time.sleep(1)
countdown_display.clear()


# Ball control
def flap():
    ball.dy = flap_strength

screen.listen()
screen.onkeypress(flap, "space")

# Game over function

game_over_flag = False

def end_game():
    global game_over_flag
    game_over_flag = True
    over = turtle.Turtle()
    over.hideturtle()
    over.penup()
    over.goto(0,0)
    over.write(f"GAME OVER\nFinal Score: {score}", align="center", font=("Arial", 30, "bold"))

# Collision detection
def check_collision(ball, pipe):
    # Pipe bounds
    pipe_left = pipe.xcor() - 30
    pipe_right = pipe.xcor() + 30
    pipe_top = pipe.ycor() + 150
    pipe_bottom = pipe.ycor() - 150

    # Ball bounds
    ball_left = ball.xcor() - ball_radius
    ball_right = ball.xcor() + ball_radius
    ball_top = ball.ycor() + ball_radius
    ball_bottom = ball.ycor() - ball_radius

    if (ball_right > pipe_left and ball_left < pipe_right) and \
       (ball_top > pipe_bottom and ball_bottom < pipe_top):
        return True
    return False


# Game loop using ontimer
def game_loop():
    global score, game_over_flag

    if game_over_flag:
        return

    # Apply gravity
    ball.dy += gravity
    ball.sety(ball.ycor() + ball.dy)

    # Move pipes
    for top, bottom in pipes:
        top.setx(top.xcor() - pipe_speed)
        bottom.setx(bottom.xcor() - pipe_speed)

        # Collision with screen borders
        if ball.ycor() > 350 or ball.ycor() < -350:
            end_game()

        # Collision with pipes
        if check_collision(ball, top) or check_collision(ball, bottom):
            end_game()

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

    screen.update()
    screen.ontimer(game_loop, 20)


# Start the game
game_loop()
screen.mainloop()