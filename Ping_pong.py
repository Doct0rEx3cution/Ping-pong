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
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < 640:
            self.rect.x += self.speed

clock = time.Clock()
FPS = 60
game = True
font = font.Font(None, 70)
Hero = Player('zoink.png', 350, 420, 5, 60, 80)

win = font.render ('YOU WIN!', True, (255, 215, 0))
lose = font.render ('YOU LOSE!', True, (255, 0, 0))


finish = False
while game:
    for e in event.get(): #для каждого события в списке событих совершаемых пользователем нашей игры
        if e.type == QUIT:
            game = False    

    if finish != True:
        window.blit(background,(0,0))

        Hero.update() #задает движение игроку

        Hero.reset() #отрисовка игрока

 
    display.update() #обновляется содержение экрана на каждом шаге цикла вайл
    clock.tick(FPS) #задается фпс (частота обновленгия)