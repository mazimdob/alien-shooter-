import pgzrun
import random
WIDTH=1000
HEIGHT=700
message=""
score=0
alien=Actor("alien")
def draw():
    screen.clear()
    screen.blit("background", (0, 0))
    alien.draw()
    screen.draw.text(message,center=(350,350),fontsize=40)
    screen.draw.text("score:{}".format(score),center=(50,50),fontsize=40)
def movealien():
    alien.x = random.randint(50, WIDTH - 50)
    alien.y = random.randint(50, HEIGHT - 50)
def on_mouse_down(pos):
    global score 
    global message
    if alien.collidepoint(pos):
        movealien()
        message="good shot"
        score+=1
    else:
        message = "missed shot "
pgzrun.go()