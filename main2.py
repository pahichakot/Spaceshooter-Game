#Spaceshooter
#Ship must touch the balloon. Once score is 10 points, game ends.
import pgzrun, random, time, os

#Set up
HEIGHT = 800
WIDTH = 800

#Comments list
comments = ["You got this!", "Watch out", "You are doing great!", "Be careful!"]
comment = random.choice(comments)
message = random.choice(comments)

comment_x = random.randint(100,700)
comment_y = random.randint(100,700)

#Get actors
ship = Actor("spaceship")
ship.pos= 50,50

#Asteroid
asteroid = Actor("asteroid")

x = random.randint(50, 750)
y = random.randint(50, 750)
asteroid.pos = x, y

#Balloon
balloon = Actor("balloon")

x = random.randint(50, 750)
y = random.randint(50, 750)
balloon.pos = x,y

#Get variables
score = 0
game_over = False

#Draw
def draw():
    screen.clear()
    ship.draw()
    balloon.draw()
    asteroid.draw()
    screen.draw.text("Score = "+str(score), (20,20), fontsize = 30, color = "white")
    if score == 1:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 2:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 3:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 4:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 5:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 6:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 7:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 8:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)
    elif score == 9:
        screen.draw.text(random.choice(comments), (comment_x,comment_y), color = "white", fontsize = 15)

    if game_over:
        screen.draw.text("Game Over ! You won !", (250, 400), fontsize = 50, color = "white")

#Moving balloon
def move_balloon():
    balloon.x = random.randint(50, 700)
    balloon.y = random.randint(50, 700)

#Moving asteroid
def move_asteroid():
    asteroid.x = random.randint(50, 750)
    asteroid.y = random.randint(50, 750)

def move_ship():
    if keyboard.left:
        ship.x = ship.x - 2
    if keyboard.right:
        ship.x = ship.x + 2
    if keyboard.up:
        ship.y = ship.y - 2
    if keyboard.down:
        ship.y = ship.y + 2
    
#Code ship to move based on arrow keys
def update():
    global score, game_over
    if keyboard.left:
        ship.x = ship.x - 2
    if keyboard.right:
        ship.x = ship.x + 2
    if keyboard.up:
        ship.y = ship.y - 2
    if keyboard.down:
        ship.y = ship.y + 2
    
    if ship.colliderect(balloon):
        score = score + 1
        move_balloon()
        move_asteroid()
        screen.draw.text(comment, (comment_x,comment_y), color = "white", fontsize = 15)
    if ship.colliderect(asteroid):
        score = score - 1
        move_balloon()
        move_asteroid()
        screen.draw.text(comment, (comment_x,comment_y), color = "white", fontsize = 15)

    if score == 10:
        game_over = True

pgzrun.go()