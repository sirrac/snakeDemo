import pygame
import math
import random

class Fruit(pygame.sprite.Sprite):
    def __init__(self):

        super().__init__()

        self.image = pygame.Surface([20, 20])
        self.image.fill((255, 165, 0))

        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(20, 1250)
        self.rect.y = random.randrange(20, 700)

class SnakeUnit(pygame.sprite.Sprite):
    def __init__(self, xVel, yVel, color, height, width, init_x, init_y, nextNode):

        super().__init__()

        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        #self.image.set_colorkey(color)

      #  pygame.draw.rect(self.image, color, pygame.Rect(init_x, init_y, width, height))

        self.rect = self.image.get_rect()
        self.xVel = xVel
        self.yVel = yVel

        self.rect.x = init_x
        self.rect.y = init_y

        self.next = nextNode


    

class FullSnake(pygame.sprite.Group):
    def __init__(self, head):
        super().__init__()
        self.head = head
        self.snakeList = [head]
        self.tail = head
        self.add(head)

        print("hello")
        #have an array of snakeheads


    def grow(self):
        
        self.snakeList.append(SnakeUnit(self.tail.xVel, self.tail.yVel, (255, 100, 98), 50, 50, self.tail.rect.x - (math.copysign(1, self.tail.xVel) * 50),
                                         self.tail.rect.y - (math.copysign(1, self.tail.yVel) * 50), None))
        self.tail.next = self.snakeList[-1]
        
        self.tail = self.snakeList[-1]
        
        self.add(self.tail)

    def update(self):

        for i in range(len(self.snakeList) - 1, 0, -1):
            node = self.snakeList[i]
            
            node.rect.x = (self.snakeList[i - 1].rect.x) 
            node.rect.y = self.snakeList[i - 1].rect.y

        head.rect.x += head.xVel
        head.rect.y += head.yVel
pygame.init()

screen = pygame.display.set_mode((1280, 720))

head = SnakeUnit(5, 0, (255, 100, 98), 50, 50, 500, 500, None)
fullSnake = FullSnake(head)


fruitGroup = pygame.sprite.Group()  
fruit = Fruit()
fruitGroup.add(fruit)


clock = pygame.time.Clock()
running = True


while running:

    for event in pygame.event.get():

        if event.type == pygame.KEYDOWN or event.type == pygame.KEYUP:

            if event.key == pygame.K_DOWN and head.yVel == 0:
                head.yVel = 5
                head.xVel = 0
            elif event.key == pygame.K_UP and head.yVel == 0:
                head.yVel = -5
                head.xVel = 0

            elif event.key == pygame.K_RIGHT and head.xVel == 0:
                head.xVel = 5
                head.yVel = 0

            elif event.key == pygame.K_LEFT and head.xVel == 0:
                head.xVel = -5
                head.yVel = 0

        
    
        if event.type == pygame.QUIT:
            running = False

    screen.fill("green")

    # RENDER YOUR GAME HERE

    #screen collision
    if head.rect.left < 0 or head.rect.top < 0 or head.rect.top + head.rect.height > 720 or head.rect.left + head.rect.width > 1280:
        pygame.time.wait(1000)
        running = False

    #Fruit collision
        
    if pygame.sprite.spritecollide(head, fruitGroup, False):
        fullSnake.grow()
        fruit.kill()
        fruit = Fruit()
        fruitGroup.add(fruit)

    fullSnake.update()
    fullSnake.draw(screen)


    fruitGroup.update()
    fruitGroup.draw(screen)
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()