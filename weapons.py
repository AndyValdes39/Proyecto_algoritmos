import pygame
import constantes
import math
from balas import Bullet
class Weapon():
    def __init__(self, imagew1, sword_attack_animation = None, base_damage = 5):
        self.og_image = imagew1
        self.angle = 0
        self.imagen = pygame.transform.rotate(self.og_image, self.angle)
        self.forma = self.imagen.get_rect()
        self.damage =  base_damage
        #Melee Atack
        self.is_attacking_melee = False
        self.melee_duration = 0  
        self.MAX_MELEE_DURATION = 10

        self.attack_frames = sword_attack_animation
        self.attack_frame_index = 0
        self.attack_update_time = pygame.time.get_ticks()
        self.attack_framerate = 50



        self.melee_cooldown = 2000 
        self.last_melee_attack_time = 0

        self.max_ammo = 10
        self.current_ammo = self.max_ammo


        self.last_shot_time = pygame.time.get_ticks() 
        self.shoot_cooldown = 200

        
    def reload_ammo(self):
        if self.current_ammo < self.max_ammo:
            self.current_ammo += 1


    def update_melee_animation(self, character_flip): 
        
        if self.is_attacking_melee and self.attack_frames:
            current_time = pygame.time.get_ticks()
            
            # Lógica de avance del frame
            if current_time - self.attack_update_time >= self.attack_framerate:
                self.attack_frame_index += 1
                self.attack_update_time = current_time
            
            # Fin del ataque: si se acaban los frames, reinicia
            if self.attack_frame_index >= len(self.attack_frames):
                self.is_attacking_melee = False
                self.attack_frame_index = 0
                return

            
            if self.attack_frame_index < len(self.attack_frames):
                self.imagen = self.attack_frames[self.attack_frame_index]
                
                self.imagen = pygame.transform.flip(self.imagen, character_flip, flip_y=False)
               
                self.forma = self.imagen.get_rect(center=self.forma.center) 

        else:
            self.attack_frame_index = 0
        


        


        
        
        


    def updatew(self, character):
        

        self.forma.center = character.shape.center

        
        self.update_melee_animation(character_flip=character.flip) 


        if not self.is_attacking_melee: 
            mouse_pos = pygame.mouse.get_pos()
            diff_x = mouse_pos[0] - self.forma.centerx
            diff_y = -(mouse_pos[1] - self.forma.centery)
            self.angle = math.degrees(math.atan2(diff_y, diff_x))
            
            
            if character.flip: 
                 self.angle = (self.angle + 180) % 360 
            
            
            self.imagen = pygame.transform.rotate(self.og_image, self.angle)



        if not self.is_attacking_melee:
            mouse_pos = pygame.mouse.get_pos()
            diff_x = mouse_pos[0] - self.forma.centerx
            diff_y = -(mouse_pos[1] - self.forma.centery)
            self.angle = math.degrees(math.atan2(diff_y, diff_x))


            
       
        if self.is_attacking_melee:
            self.melee_duration += 1
            if self.melee_duration > self.MAX_MELEE_DURATION:
                self.is_attacking_melee = False
                self.melee_duration = 0

#Mover Arma
            mouse_pos = pygame.mouse.get_pos()
            diff_x = mouse_pos[0] - self.forma.centerx
            diff_y = -(mouse_pos[1] - self.forma.centery)
            self.angle = math.degrees(math.atan2(diff_y, diff_x))

        if character.flip == False:

           self.forma.x = self.forma.x + character.shape.width/2

           self.rotate_shotgun(False)
        
        if character.flip == True:
           
           self.forma.x = self.forma.x - character.shape.width/2
           self.rotate_shotgun(True)
 
    def rotate_shotgun(self, rotate):
          
        if rotate == True:
            gun_rotate = self.og_image



            gun_rotate= pygame.transform.flip(gun_rotate, flip_x=True, flip_y= False)


        self.imagen = pygame.transform.rotate(self.og_image, self.angle)

        self.forma = self.imagen.get_rect(center=self.forma.center)


    def drawing(self, interface):
        interface.blit(self.imagen, self.forma)
        #pygame.draw.rect(interface, constantes.COLOR_WEAPON, self.forma, width=1)



    def shoot(self, current_time, imagen_bullet):

       if self.current_ammo > 0 and current_time - self.last_shot_time >= self.shoot_cooldown:

            self.last_shot_time = current_time  # Restablece el cooldown
            self.current_ammo -= 1             # Consume la bala (solo si la condición es verdadera)
            
            new_bullet = Bullet(
                x=self.forma.centerx, 
                y=self.forma.centery,
                angle=self.angle,
                image=imagen_bullet
            )
            return new_bullet
            
       return None 
        
        
        

    


    def start_melee_attack(self):
        
        current_time = pygame.time.get_ticks()

        # Verifica si han pasado 3 segundos desde el último ataque
        if current_time - self.last_melee_attack_time >= self.melee_cooldown:
            if not self.is_attacking_melee:
                self.is_attacking_melee = True
                self.melee_duration = 0
                self.last_melee_attack_time = current_time # Reinicia el temporizador
                return True
        return False
        

    def get_melee_cooldown_time(self, current_time):
        
        time_since_last_attack = current_time - self.last_melee_attack_time
        
       
        if time_since_last_attack < self.melee_cooldown:
            
            remaining_ms = self.melee_cooldown - time_since_last_attack
            remaining_seconds = math.ceil(remaining_ms / 1000)
            return remaining_seconds
        
        
        return 0
