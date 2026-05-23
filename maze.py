from pygame import *


class GameSprite(sprite.Sprite):
    def __init__(self, image_, speed, rect_y, rect_x):
        super().__init__()
        self.image = transform.scale(image.load(image_),(65, 65))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.y = rect_y
        self.rect.x = rect_x
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 440:
            self.rect.y += self.speed
        if keys_pressed[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 635:
            self.rect.x += self.speed
             
class Enemy(GameSprite):
    def __init__(self, image_, speed, rect_y, rect_x):
        super().__init__(image_, speed, rect_y, rect_x)
        self.direction = 'left'
    def update(self):
        speed = 10
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x > win_width - 85:
            self.direction = 'left'
        if  self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_widht, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.widht = wall_widht
        self.height = wall_height
        self.image = Surface((self.widht, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        window.blit(self.image,(self.rect.x, self.rect.y))


win_width = 700
win_up = 500
window = display.set_mode((win_width , win_up))
display.set_caption("CS GO")
background = transform.scale(image.load("fon.png"),(700 , 500))
hero = Player("deko.png", 5, 420, 5)
cyborg = Enemy("monesy.png", 2, 280, 420)
treasure = GameSprite("wtf.jpg", 0, 420, 580)
wall = Wall(134, 2, 192, 270, 0, 10, 425)
wall_2 = Wall(134, 2, 192, 400, 90, 10, 325)#
wall_3 = Wall(134, 2, 192, 400, 90, 70 , 10)
wall_4 = Wall(134, 2, 192, 100, 90, 10, 425)
wall_5 = Wall(134, 2, 192, 470, 90, 10 , 500)#
clock = time.Clock()
fps = 60
mixer.init()
mixer.music.load("music.mp3")
mixer.music.play
mixer.music.play(-1)
#kick = mixer.Sound("lose.mp3")
money = mixer.Sound("money.ogg")


game = True
finish = False


font.init()
font = font.Font(None, 70)
win = font.render("YOU WIN!", True, (255, 215, 0))
lose = font.render("YOU LOSE!", True, (255, 0, 0))
lol = font.render("lol", True, (255, 0, 0))


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        window.blit(background, (0, 0))
        hero.reset()        
        hero.update()
        cyborg.reset()
        cyborg.update()
        wall.draw_wall()
        wall_2.draw_wall()
        wall_3.draw_wall()
        wall_4.draw_wall()
        wall_5.draw_wall()
        treasure.reset()
        if sprite.collide_rect(hero, treasure):
            finish = True
            window.blit(win, (225, 250))

        if sprite.collide_rect(hero, cyborg) or sprite.collide_rect(hero, wall) or sprite.collide_rect(hero, wall_3) or sprite.collide_rect(hero, wall_4) :
            finish = True
            window.blit(lose, (225, 250))
            #kick.play()
        if sprite.collide_rect(hero, wall_5):
            wall_2 = Wall(134, 2, 192, 400, 90, 10, 450)
            hero = Player("deko.png", 0, 425, 407)
            window.blit(lol, (300, 250))
            #kick.play()
            finish = True
    display.update()
    clock.tick(fps)

