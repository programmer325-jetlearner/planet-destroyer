import pgzrun
import random

WIDTH=1200
HEIGHT=600
TITLE="planet destroyer"


score=0
lives=3
is_game_over=False
speed=5
planets=[]
bullets=[]


ship=Actor("spaceship")
ship.pos=(600,540)

for i in range(8):
    planet=Actor("planet")
    planet.x=random.randint(0,WIDTH-80)
    planet.y=random.randint(-100,0)
    planets.append(planet)

def on_key_down(key):
    if key==keys.SPACE:
        bullet=Actor("bullet")
        bullet.x=ship.x
        bullet.y=ship.y-50
        bullets.append(bullet)

def display_score():
    screen.draw.text(f"score: {score}",(50,30))
    screen.draw.text(f"lives: {lives}",(50,60))

def draw():
    if lives>0:
        screen.clear()
        screen.fill("dark grey")
        ship.draw()
        for planet in planets:
            planet.draw()
        for bullet in bullets:
            bullet.draw()
        display_score()
    else:
        game_over_screen()

def update():
    global score, lives

    if keyboard.left:
        ship.x -= speed
        if ship.x <= 0:
            ship.x = 0
    if keyboard.right:
        ship.x += speed
        if ship.x >= WIDTH:
            ship.x = WIDTH
    
    for bullet in bullets:
        if bullet.y <= 0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10
    
    for planet in planets:
        planet.y += 5
        if planet.y > HEIGHT:
            planet.x = random.randint(0, WIDTH - 80)
            planet.y = random.randint(-100, 0)
        
        
        
        for bullet in bullets:
            if planet.colliderect(bullet):
                score+=100
                planets.remove(planet)
                bullets.remove(bullet)
        
        if planet.colliderect(ship):
            lives-=1
            planets.remove(planet)
            if lives==0:
                is_game_over=True
    
    
    if len(planets)<8:
        planet=Actor("planet")
        planet.x = random.randint(0, WIDTH - 80)
        planet.y = random.randint(-100, 0)
        planets.append(planet)


def restart_game():
    global score, lives, bullets, aliens
    score=0
    lives=3
    bullets=[]
    planets=[]
    for i in range(8):
      planet = Actor("planet")
      planet.x = random.randint(0, WIDTH - 80)
      planet.y = random.randint(-100, 0)
      planets.append(planet)

def game_over_screen():
    screen.clear()
    screen.fill("dark blue")
    screen.draw.text("GAME OVER!",(WIDTH//2-225,HEIGHT//2),fontsize=60,color="light grey")
    screen.draw.text(f"final score: {score}",(WIDTH//2-225,HEIGHT//2+50),fontsize=40,color="light gray")
    screen.draw.text("press SPACE to play again",(WIDTH//2-225,HEIGHT//2+100),fontsize=60,color="white")

    if keyboard.SPACE:
        restart_game() 



    

    











pgzrun.go()
