import pgzrun
import random
import time 
current=time.time()
limit=2
WIDTH=1500
HEIGHT=1000
message=""
score=0
c="white"
alien=Actor("alien")
def draw():
    screen.clear()
    screen.blit("background", (0, 0))
    alien.draw()
    screen.draw.text(message,center=(350,350),fontsize=100,color=c )
    screen.draw.text("score:{}".format(score),center=(100,50),fontsize=80)
def movealien():
    global current
    alien.x = random.randint(50, WIDTH - 50)
    alien.y = random.randint(50, HEIGHT - 50)
    current=time.time()
def update():
    global message,c 
    if time.time()-current>limit:
        message="missed shot "
        c="red"
        movealien()
def on_mouse_down(pos):
    global score 
    global message,c
    if alien.collidepoint(pos):
        movealien()
        message="good shot"
        c="green"
        score+=1
    else:
        message = "missed shot "
        c="red"
pgzrun.go()
