import pygame
import math
import constantes

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, angle, image, speed =constantes.BULLET_SPEED):
        
        self.original_image = image
        self.angle = angle
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.is_dead = False
       
        self.image = pygame.transform.rotate(self.original_image, -self.angle)
        
        self.rect = self.image.get_rect(center=(x, y))
        
        self.speed = speed
       
        
        rad_angle = math.radians(self.angle)
        
        
        self.delta_x = self.speed * math.cos(rad_angle)
        
        self.delta_y = self.speed * -math.sin(rad_angle) 


        self.delta_y = self.speed * -math.sin(rad_angle) 

        
        


    def update(self):
        if self.is_dead:
            return
        

        self.rect.x += self.delta_x
        self.rect.y += self.delta_y

        
        if self.rect.right < 0 or self.rect.left > constantes.WIDTH_WINDOW or \
           self.rect.bottom < 0 or self.rect.top > constantes.HEIGHT_WINDOW:
            self.is_dead = True




    

    def draw(self, interface):
        if not self.is_dead: 
            interface.blit(self.image, self.rect)

    def kill(self):
        self.is_dead = True