from math import fabs, sqrt
from random import randint


########################################### PLAYER CLASS
class Player:
    HP = 100
    SPEED = 1
    moving = False
    recovered = True
    
    player = Actor('player')

    def set_Player_Position(self,x,y):
        self.player.x = x
        self.player.y = y
    def get_Player_Position(self):
        return self.player.pos
    def get_Player_xPosition(self):
        return self.player.x
    def get_Player_yPosition(self):
        return self.player.y
    
    
    def Draw_Player(self):
        self.player.draw()

    def Player_Movement(self):

        # Animation
        self.Player_Animate_Movement()

        # Running Check
        self.Player_Run()

        # Movement
        self.Player_Move()
        

    def Player_Move(self):
        vector_x = keyboard.right - keyboard.left
        vector_y = keyboard.down - keyboard.up

        if (fabs(vector_x) + fabs(vector_y)) > 1:
            self.player.x += sqrt(fabs(vector_x/2)) * self.SPEED * vector_x
            self.player.y += sqrt(fabs(vector_y/2)) * self.SPEED * vector_y
        else:
            self.player.x += self.SPEED * vector_x
            self.player.y += self.SPEED * vector_y

    def Player_Run(self):
        if (keyboard.lshift):
            self.SPEED = 2
        else:
            self.SPEED = 1
    
    def Player_Animate_Movement(self):

        if self.moving:
            clock.schedule(self.set_Player_IDLE, 0.25)
        elif not self.moving and self.SPEED == 1:
            clock.schedule(self.set_Player_Walk, 0.25)
        elif not self.moving and self.SPEED > 1:
            clock.schedule(self.set_Player_Run, 0.25)


    def set_Player_IDLE(self):
        self.player.image = 'player'
        if(self.moving):
            sounds.move_c.play()
        self.moving = False

    def set_Player_Walk(self):
        self.player.image = 'player_walk'
        self.moving = True

    def set_Player_Run(self):
        self.player.image = 'player_run'
        self.moving = True

    def Detect_Collision_Enemy(self, collision):
        if(collision):
            if(self.recovered):
                sounds.hurt_a.play()
                self.recovered = False
                self.HP -= 5 + randint(0, 8)
                # print(self.HP)
                clock.schedule(self.Recover_Time, 0.3)

    def Recover_Time(self):
        self.recovered = True
        


        

########################################### END PLAYER CLASS

########################################### ENEMY CLASS
class Enemy:
    HP = 10
    SPEED = 0.5

    enemy = Actor('enemy')

    def set_Enemy_Position(self,x,y):
        self.enemy.x = x
        self.enemy.y = y
    def get_Enemy_Position(self):
        return self.enemy.pos

    def Enemy_Movement(self, player_x, player_y):
        vector_x = player_x - self.enemy.x
        vector_y = player_y - self.enemy.y
        magnitude = sqrt(vector_x**2 + vector_y**2)

        normalized_x = vector_x / magnitude
        normalized_y = vector_y / magnitude

        self.enemy.x += normalized_x * self.SPEED
        self.enemy.y += normalized_y * self.SPEED

    def Draw_Enemy(self):
        self.enemy.draw()

    def Detect_Player_Collision(self, player_pos):
        return self.enemy.collidepoint(player_pos)


########################################### MAIN

WIDTH = 500
HEIGHT = 500

player = Player()
enemy = Enemy()

enemy.set_Enemy_Position(randint(5, WIDTH-5), randint(5, HEIGHT-5))
player.set_Player_Position(WIDTH/2, HEIGHT/2)

def draw():
    screen.clear()
    player.Draw_Player()
    enemy.Draw_Enemy()

def update():
    if keyboard.right or keyboard.left or keyboard.up or keyboard.down:
        player.Player_Movement()

    player_x = player.get_Player_xPosition()
    player_y = player.get_Player_yPosition()

    enemy.Enemy_Movement(player_x, player_y)
    player.Detect_Collision_Enemy(enemy.Detect_Player_Collision(player.get_Player_Position()))

