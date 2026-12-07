from pygame import *

mixer.init()
font.init()
window = display.set_mode ((700,500))
display.set_caption('Пинг-понг')
background = transform.scale(image.load('background.jpg'),(700,500))

class GameSprite (sprite.Sprite):
    def __init__ (self, player_image, player_x, player_y, player_speed, w, h):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player (GameSprite):
    def update_R(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 420:
            self.rect.y += self.speed
    def update_L(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 420:
            self.rect.y += self.speed

clock = time.Clock()
FPS = 60
game = True
font = font.Font(None, 70)
Hero_R = Player('zoink.png', 620, 250, 5, 80, 80)
Hero_L = Player ('wpopoff.png', 0, 250, 5, 80, 80)
ball = GameSprite('ORB.png', 310, 255, 0, 80, 80)

win_L = font.render ('ZOINK WIN!', True, (255, 215, 0))
win_R = font.render ('WPOPOFF WIN!', True, (255, 215, 0))

speed_x = 3
speed_y = 3

finish = False
while game:
    for e in event.get(): #для каждого события в списке событих совершаемых пользователем нашей игры
        if e.type == QUIT:
            game = False    

    if finish != True:
        window.blit(background,(0,0))


        ball.rect.x += speed_x
        ball.rect.y += speed_y

        Hero_R.update_R() #задает движение игроку
        Hero_L.update_L()

        Hero_R.reset() #отрисовка игрока
        Hero_L.reset()
        ball.reset()


        if ball.rect.y < 0:
            speed_y*= -1
        if ball.rect.y > 420:
            speed_y*= -1
        if sprite.collide_rect(ball, Hero_L):
            speed_x= abs(speed_x)
        if sprite.collide_rect(ball, Hero_R):
            speed_x= -abs(speed_x)

        if ball.rect.x > 700:
            window.blit(win_R, (250, 250))
            finish = True
        if ball.rect.x < 0:
            window.blit(win_L, (250, 250))
            finish = True


    display.update() #обновляется содержение экрана на каждом шаге цикла вайл
    clock.tick(FPS) #задается фпс (частота обновленгия)
