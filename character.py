import pygame
import constantes


class CAthero():
    def __init__(self, x, y, animation):
        self.flip = False
        self.animations = animation
        #Frames
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()        
        self.image = animation [self.frame_index]  
        self.shape = self.image.get_rect()
        self.shape.center = (x,y)
        self.current_weapon = None
        

        #Health

        self.salud_maxima = 500
        self.salud = self.salud_maxima
        self.is_dead = False 


    def update_animation1(self):
        cooldown_animation1 = 400
        self.image = self.animations[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >=cooldown_animation1:
            self.frame_index = self.frame_index + 1
            self.update_time = pygame.time.get_ticks()
        if self.frame_index >= len(self.animations):
            self.frame_index = 0

        




    
    def draw(self, interface):
        flipped_image = pygame.transform.flip(self.image, self.flip, flip_y=False )
        interface.blit(flipped_image, self.shape)
        
        #pygame.draw.rect(interface, constantes.AQUA, self.shape)


    def movement(self, delta_x, delta_y):
        if delta_x < 0:
           self.flip = True
        if delta_x > 0:
           self.flip = False
            
        self.shape.x = self.shape.x + delta_x
        self.shape.y = self.shape.y + delta_y




  


    def take_damage(self, amount):
        self.salud -= amount

        if self.salud <= 0:
            self.salud = 0
            self.is_dead = True
            
            print("El jugador ha muerto.") 
            return True 
        
        print(f"Vida actual: {self.salud}")
        return False 








    


    





