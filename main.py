import pgzrun
import random
import time

WIDTH=500
HEIGHT=500


lines=[]
start=0
satellites=[]

def satelite_code():
    global start
    for i in range(8):
        s=Actor("satelite")
        s.pos=random.randint(20,480),random.randint(20,480)
        satellites.append(s)
    start=time.time()

    


def draw():
    global start
    N=1
    screen.blit('space',(0,0))
    for s in satellites:
        s.draw()
        screen.draw.text(str(N),(s.x,s.y+15))
        N=N+1

    for line in lines:
        screen.draw.line(line[0],line[1],(255,255,255))

    if next_satellite<=no_of_satellites:
        total_time=time.time()-start
        total_time=round(total_time,2)
        screen.draw.text(str(total_time),(50,50))






    

next_satellite=0
no_of_satellites=8

def on_mouse_down(pos):
    global lines,next_satellite,no_of_satellites
    if next_satellite<no_of_satellites:
        if satellites[next_satellite].collidepoint(pos):
            if next_satellite:
                lines.append((satellites[next_satellite-1].pos,satellites[next_satellite].pos))
            next_satellite=next_satellite+1
        else:
            lines=[]
            next_satellite=0








satelite_code()


pgzrun.go()



