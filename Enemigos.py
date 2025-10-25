import pygame
import constantes 
from character import CAthero 
from balas import Bullet
import math
class CatEnemy():
    def __init__(self, x, y, animation, speed):
        self.flip = False
        self.animations = animation
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()        
        self.image = animation [self.frame_index]  
        self.shape = self.image.get_rect()
        self.shape.center = (x,y)
        self.speed = speed 

        self.health_max = 20 
        self.health = self.health_max
        self.is_dead = False
        self.death_animation_finished = False 
        self.death_frame_index = 0
        self.death_update_time = 0



        self.base_score = 100


        #Attack
        self.attack_cooldown = 2000
        self.last_attack_time = pygame.time.get_ticks()

        self.shoot_cooldown = 4000
        self.last_shoot_time = pygame.time.get_ticks()
        self.bullets_per_shot = 2




    def can_attack(self):
        
        current_time = pygame.time.get_ticks()
        if current_time - self.last_attack_time >= self.attack_cooldown:
            self.last_attack_time = current_time 
            return True
        return False



    

    def update_animation(self):
        
        cooldown_animation = 400
        self.image = self.animations[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >= cooldown_animation:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
        if self.frame_index >= len(self.animations):
            self.frame_index = 0



    
    
    def draw(self, interface, death_animation_frames):

        

        original_center = self.shape.center 

        if self.is_dead:
            
            cooldown_animation = 1000 
            
            if self.death_frame_index < len(death_animation_frames):
                
                
                self.image = death_animation_frames[self.death_frame_index]
                
                
                self.shape = self.image.get_rect(center=original_center)
                
                
                if pygame.time.get_ticks() - self.death_update_time >= cooldown_animation:
                    self.death_frame_index += 1
                    self.death_update_time = pygame.time.get_ticks()
            else:
                self.death_animation_finished = True 
                return 
        
        
        flipped_image = pygame.transform.flip(self.image, self.flip, flip_y=False )
        interface.blit(flipped_image, self.shape)
        
    

    
    def take_damage(self, damage_amount):
        if self.is_dead:
            return False
            
        self.health -= damage_amount
        
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            self.death_update_time = pygame.time.get_ticks()
            return True
            
        return False

    def update_animation(self):
        if self.is_dead: # No actualizar la animación de movimiento si está muerto
            return
        
        cooldown_animation = 400
        self.image = self.animations[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >= cooldown_animation:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
        if self.frame_index >= len(self.animations):
            self.frame_index = 0










    def follow_target(self, target):
        
        target_x = target.shape.centerx
        target_y = target.shape.centery
        
        delta_x = 0
        delta_y = 0

        # Movement Logic
        if self.shape.centerx < target_x:
            delta_x = self.speed
            self.flip = False 
        elif self.shape.centerx > target_x:
            delta_x = -self.speed
            self.flip = True  

        if self.shape.centery < target_y:
            delta_y = self.speed
        elif self.shape.centery > target_y:
            delta_y = -self.speed
            
        # Update location
        self.shape.x += delta_x
        self.shape.y += delta_y



    def shoot(self, target, imagen_bullet2):
        if self.is_dead:
            return []
        current_time = pygame.time.get_ticks()
        new_bullets = []

        if current_time - self.last_shoot_time >= self.shoot_cooldown:
            self.last_shoot_time = current_time

            
            diff_x = target.shape.centerx - self.shape.centerx
            diff_y = -(target.shape.centery - self.shape.centery) 
            base_angle = math.degrees(math.atan2(diff_y, diff_x))

            
            for i in range(self.bullets_per_shot):
                offset = 0
                if i == 0:
                    offset = -5 
                else:
                    offset = 5
                
                final_angle = base_angle + offset

                new_bullet = Bullet(
                    x=self.shape.centerx,
                    y=self.shape.centery,
                    angle=final_angle,
                    image=imagen_bullet2
                )
                new_bullets.append(new_bullet)
                new_bullet = Bullet(self.shape.centerx, self.shape.centery, final_angle, imagen_bullet2, speed=constantes.ENEMY_BULLET_SPEED)
            return new_bullets
        
        return []



