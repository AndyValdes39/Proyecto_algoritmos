
# Proyecto Final – Juego en Python # Nombre: Andy David Valdes # Juego: Project Game # Fecha: 24/10/2025 # Carrera: Ingeniería en Sistemas



import pygame
import random
import constantes
from character import CAthero
from weapons import Weapon
from Enemigos import CatEnemy
from balas import Bullet
pygame.init()


window = pygame.display.set_mode((constantes.WIDTH_WINDOW, constantes.HEIGHT_WINDOW))
pygame.display.set_caption("Project Game")

def escalar_img(image, scale):
    w = image.get_width()
    h = image.get_height()
    animated1 = pygame.transform.scale(image, size=(w*scale, h*scale))
    return animated1





class GameOverAnimation:
    
    def __init__(self, animation_frames, framerate=150):
        self.frames = animation_frames
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        self.framerate = framerate 
        self.is_finished = False

    def update(self):
        if not self.is_finished and self.frames:
            current_time = pygame.time.get_ticks()
            if current_time - self.update_time >= self.framerate:
                self.frame_index += 1
                self.update_time = current_time
                if self.frame_index >= len(self.frames):
                    self.frame_index = len(self.frames) - 1 
                    self.is_finished = True


    def draw(self, interface):
        if self.frames:
            image = self.frames[self.frame_index]
            rect = image.get_rect(center=(constantes.WIDTH_WINDOW // 2, constantes.HEIGHT_WINDOW // 2))
            interface.blit(image, rect)
            
            
            
def draw_number_as_images(interface, number, x, y, image_dict):
   
    
    number_str = str(number)
    x_offset = 0
    
    for digit in number_str:
        digit_int = int(digit)
        
        image = image_dict.get(digit_int) or image_dict.get(1) 
            
        if image:
            interface.blit(image, (x + x_offset, y))
            x_offset += image.get_width() + 2




def draw_map(interface, game_map):
    """Dibuja el mapa base (suelo) y las paredes."""
    tile_size = constantes.TILE_SIZE
    
    
    
    
    for row_index, row in enumerate(game_map):
        for col_index, tile in enumerate(row):
            if tile == 1:
                
                rect = pygame.Rect(col_index * tile_size, row_index * tile_size, tile_size, tile_size)
                pygame.draw.rect(interface, constantes.GRIS, rect) # Usaremos un color marrón oscuro para las paredes


def get_walls_rects(game_map):
    
    walls = []
    tile_size = constantes.TILE_SIZE
    for row_index, row in enumerate(game_map):
        for col_index, tile in enumerate(row):
            if tile == 1:
                
                wall_rect = pygame.Rect(col_index * tile_size, row_index * tile_size, tile_size, tile_size)
                walls.append(wall_rect)
    return walls


ALL_WALLS = get_walls_rects(constantes.GAME_MAP)




def start_new_round(round_number, enemies_count, enemy_animation, enemy_list, window_width, window_height, speed):
    
    
    num_to_spawn = enemies_count + (round_number - 1) 

    
    new_enemies = []
    
    
    global ALL_WALLS
    
    
    temp_enemy_img = enemy_animation[0] if enemy_animation else None
    
    
    for _ in range(num_to_spawn):
        
        spawned_successfully = False
        attempts = 0 
        max_attempts = 100 
        
        while not spawned_successfully and attempts < max_attempts:
            
            
            x = random.choice([random.randint(50, window_width // 4), random.randint(window_width * 3 // 4, window_width - 50)])
            y = random.choice([random.randint(50, window_height // 4), random.randint(window_height * 3 // 4, window_height - 50)])
            
            
            if temp_enemy_img:
                
                temp_rect = temp_enemy_img.get_rect(x=x, y=y) 
            else:
                
                tile_size = constantes.TILE_SIZE 
                temp_rect = pygame.Rect(x, y, tile_size, tile_size)
            
            
            
            
            
            collides = False
            for wall in ALL_WALLS:
                if temp_rect.colliderect(wall):
                    collides = True
                    break
            
            
            if not collides:
                
                new_enemy = CatEnemy(x=x, y=y, animation=enemy_animation, speed=speed * (1 + round_number * 0.1)) 
                new_enemies.append(new_enemy) 
                spawned_successfully = True
            
            attempts += 1 
        
        if attempts >= max_attempts and not spawned_successfully:
            print(f"Advertencia: No se pudo desovar un enemigo después de {max_attempts} intentos.")


    enemy_list.extend(new_enemies)
    
    return num_to_spawn




#Animations

animation = []
for i in range (4):
    file_rute = f"images//Personaje//Quieto//quieto_{i}.png"
    img = pygame.image.load(file_rute)
    img = escalar_img(img, constantes.SCALE)
    animation.append(img)



enemy_animation = []
for i in range (7):
    file_rute_enemy = f"images//Enemigos//Enemy1_{i}.png" 
    img = pygame.image.load(file_rute_enemy)
    img = escalar_img(img, constantes.SCALE_ENEMY) 
    enemy_animation.append(img)


death_animation = []
for i in range (5):
    file_rute_death = f"images//Menus//Muerte//death_{i}.png"
    img = pygame.image.load(file_rute_death)
    img = escalar_img(img, constantes.SCALE_DEATH_SCREEN)
    death_animation.append(img)

enemy_death_animation = []
for i in range (1): 
    file_rute_enemy_death = f"images//Enemigos//Emuerto.png" 
    try:
        img = pygame.image.load(file_rute_enemy_death)
        img = escalar_img(img, constantes.SCALE_ENEMY) 
        enemy_death_animation.append(img)
    except pygame.error:
        print(f"Advertencia: No se encontró la imagen de muerte del enemigo en {file_rute_enemy_death}")
        break

cooldown_numbers_images = {}

for i in range(10): 
    
    file_rute_number = f"images//Numeros//Number_{i}.png" 
    try:
        img = pygame.image.load(file_rute_number).convert_alpha()
        
        img = pygame.transform.scale(img, (40, 40)) 
        cooldown_numbers_images[i] = img
    except pygame.error:
        print(f"Advertencia: No se encontró la imagen del número {i} en {file_rute_number}")
        

try:
    imagen_sword_ready = pygame.image.load("images//Personaje//Armas//sword_lista.png").convert_alpha()
    imagen_sword_ready = pygame.transform.scale(imagen_sword_ready, (40, 40)) 
except pygame.error:
    print("Advertencia: No se encontró la imagen de espada")

sword_attack_animation = []
      

for i in range(7):
    file_rute_sword = f"images//Personaje//Armas//Animacion_S//ataque_sword_{i}.png"
    try:
        img = pygame.image.load(file_rute_sword).convert_alpha()
        img = escalar_img(img, constantes.SCALE)
        sword_attack_animation.append(img)
    except pygame.error:
        print(f"Advertencia: No se encontró la imagen de ataque de espada")
        break

     








#Images

imagen_ammo = pygame.image.load(f"images//Personaje//Armas//ammo.png")
imagen_ammo = escalar_img(imagen_ammo, constantes.SCALE_AMM0)
imagen_floor = pygame.image.load(f"images//Mapa//floor.png")
imagen_floor = pygame.transform.scale(imagen_floor, (constantes.WIDTH_WINDOW, constantes.HEIGHT_WINDOW))
imagen_melee = pygame.image.load(f"images//Personaje//Armas//sword.png")
imagen_shotgun = pygame.image.load (f"images//Personaje//Armas//shotgun.png")
imagen_shotgun = escalar_img(imagen_shotgun, constantes.SCALE_WEAPON)
imagen_melee = escalar_img(imagen_melee, constantes.SCALE_MELEE)
imagen_bullet = pygame.image.load(f"images//Personaje//Armas//balaA.png")
imagen_bullet = escalar_img(imagen_bullet, constantes.SCALE_BULLET)
imagen_bullet2 = pygame.image.load(f"images//Enemigos//balaM.png")
imagen_bullet2 = escalar_img(imagen_bullet2, constantes.SCALE_BULLET_ENEMY)




# Coordenadas para centrar el personaje
center_x = constantes.WIDTH_WINDOW // 2
center_y = constantes.HEIGHT_WINDOW // 2

# Instancia el jugador en el centro
Player = CAthero(x=center_x, y=center_y, animation = animation) 

# Asegúrate de mantener estas líneas después de la inicialización del Player
Shotgun = Weapon(imagen_shotgun, sword_attack_animation)
Sword = Weapon(imagen_melee, sword_attack_animation=sword_attack_animation) 
# ...



 




Shotgun.damage = 10 
Sword.damage = 5






Player.current_weapon = Sword

bullet_list = [] 

enemy_bullet_list = [] 


Enemy = CatEnemy(x=700, y=100, animation=enemy_animation, speed=1.5)

enemy_list = []


#Movement
move_up = False
move_down = False
move_left = False
move_right = False






time = pygame.time.Clock()

death_timer = 0
constantes.DEATH_ANIMATION_DURATION = 150

imagen_melee = pygame.image.load(f"images//Personaje//Armas//sword.png")
imagen_shotgun = pygame.image.load (f"images//Personaje//Armas//shotgun.png")















game_over_animation = GameOverAnimation(death_animation, framerate=150)
game_over_state = False 
score = 0
score_increase_factor = 0.05

current_round = 1
enemies_to_spawn = 1 
round_in_progress = True
display_round_start = False
round_display_timer = 0
MAX_ROUND_DISPLAY_TIME = 90 


try:
    imagen_round_indicator = pygame.image.load("images//Menus//Ronda.png") 
    imagen_round_indicator = escalar_img(imagen_round_indicator, constantes.SCALE_RONDA)
except pygame.error:
    print("Advertencia: No se encontró la imagen del indicador de ronda.")
    imagen_round_indicator = None






enemies_to_spawn = start_new_round(current_round, enemies_to_spawn, enemy_animation, enemy_list, 
                                   constantes.WIDTH_WINDOW, constantes.HEIGHT_WINDOW, 1.0) # Usa la velocidad inicial
round_in_progress = True





running = True

while running == True:

    time.tick(constantes.FPS)
    window.blit(imagen_floor, (0, 0))

    draw_map(window, constantes.GAME_MAP)

    
     
    for event in pygame.event.get():
          if event.type == pygame.QUIT:
           
            running = False

          
          if not Player.is_dead:
            
            if event.type == pygame.KEYDOWN:
              if event.key == pygame.K_a:
                move_left = True
              if event.key == pygame.K_d:
                move_right = True
              if event.key == pygame.K_w:
                move_up = True
              if event.key == pygame.K_s:
                move_down = True

              if event.key == pygame.K_e: 
                if Player.current_weapon == Sword:
                    Player.current_weapon = Shotgun
                else:
                    Player.current_weapon = Sword

            if event.type == pygame.KEYUP:
                 if event.key == pygame.K_a:
                    move_left = False
                 if event.key == pygame.K_d:
                    move_right = False
                 if event.key == pygame.K_w:
                    move_up = False
                 if event.key == pygame.K_s:
                    move_down = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if Player.current_weapon == Shotgun:
                        new_bullet = Player.current_weapon.shoot(pygame.time.get_ticks(), imagen_bullet)
                        if new_bullet: 
                            bullet_list.append(new_bullet)
                    elif Player.current_weapon == Sword:
                        Player.current_weapon.start_melee_attack()


    for bullet in bullet_list:
            for wall in ALL_WALLS:
                 if bullet.rect.colliderect(wall):
                    # Invertir la dirección y reposicionar (misma lógica que la bala enemiga)
                    bullet.delta_x *= -1
                    bullet.delta_y *= -1
                    
                    if bullet.delta_x < 0: 
                        bullet.rect.right = wall.left
                    elif bullet.delta_x > 0: 
                        bullet.rect.left = wall.right
                        
                    if bullet.delta_y < 0: 
                        bullet.rect.bottom = wall.top
                    elif bullet.delta_y > 0: 
                        bullet.rect.top = wall.bottom
                        
                    break
      
    for bullet in bullet_list:
        bullet.update()
        bullet.draw(window)
        bullet_list = [bullet for bullet in bullet_list if bullet.rect.right > 0 and bullet.rect.left 
                   < constantes.WIDTH_WINDOW and bullet.rect.bottom > 0 and bullet.rect.top < 
                   constantes.HEIGHT_WINDOW]

    


    if not Player.is_dead:
        delta_x = 0
        delta_y = 0
        if move_right:
           delta_x += constantes.SPEED  
        if move_left:
           delta_x -= constantes.SPEED # ✅ CORRECCIÓN: Usar -= en lugar de += -
        if move_up:
           delta_y -= constantes.SPEED
        if move_down:
           delta_y += constantes.SPEED
        
        # Guardar la posición antigua
        old_x, old_y = Player.shape.x, Player.shape.y

        # 1. Aplicar movimiento COMPLETO (X e Y) en un solo paso
        Player.movement(delta_x, delta_y)

        # 2. Corregir colisiones
        for wall in ALL_WALLS:
            if Player.shape.colliderect(wall):
                
                # Si colisiona, restaurar a la posición antigua para evitar que se pegue o se salga
                Player.shape.x = old_x
                Player.shape.y = old_y
                
                # Intentar mover SOLO en X y corregir
                Player.shape.x += delta_x
                for wall_x in ALL_WALLS:
                    if Player.shape.colliderect(wall_x):
                        Player.shape.x = old_x
                
                # Intentar mover SOLO en Y y corregir
                Player.shape.y += delta_y
                for wall_y in ALL_WALLS:
                    if Player.shape.colliderect(wall_y):
                        Player.shape.y = old_y
                
                # Una vez corregido, salir del bucle de colisiones
                break







        for bullet in bullet_list:
            if not bullet.is_dead:
             for enemy in enemy_list:
                if not enemy.is_dead and enemy.shape.colliderect(bullet.rect):
                    
                   
                    enemy_died = enemy.take_damage(Shotgun.damage)
                    bullet.kill() 
                    
                    
                    if enemy_died and enemy.is_dead:
                        base_kill_score = enemy.base_score
                        score += base_kill_score

                    break

    
        death_timer = 0


    
    font_score = pygame.font.SysFont(None, 40)
    text_score = font_score.render("SCORE:", True, constantes.BLANCO)
    window.blit(text_score, (10, 10))
    draw_number_as_images(window, score, 10 + text_score.get_width() + 5, 10, cooldown_numbers_images)

    if Player.current_weapon == Sword and Player.current_weapon.is_attacking_melee:
        
           

      for enemy in enemy_list: 
            sword_rect = Player.current_weapon.forma.inflate(10, 10)

            if not enemy.is_dead and sword_rect.colliderect(enemy.shape):
                
                enemy_died = enemy.take_damage(Player.current_weapon.damage) 

                if enemy_died and enemy.is_dead:
                
                  base_kill_score = enemy.base_score 
                  score += base_kill_score
                  Shotgun.reload_ammo()
    
    
        
        
        


        
    
                

    for enemy in enemy_list:
        
        if Player.shape.colliderect(enemy.shape) and enemy.can_attack():
             damage_amount = 5
             Player.take_damage(damage_amount)
        


    if not Player.is_dead: 
        
          Player.current_weapon.updatew(Player)

    #Update animation1
    Player.update_animation1()




    

    

    #Enemy Logic
    if not Player.is_dead:
        for enemy in enemy_list:
            if not enemy.is_dead:

                old_x, old_y = enemy.shape.x, enemy.shape.y 
                
                enemy.follow_target(Player) 

                
                for wall in ALL_WALLS:
                    if enemy.shape.colliderect(wall):
                        
                        enemy.shape.x = old_x
                        enemy.shape.y = old_y 
                        
                        break 
                
                
                new_bullets = enemy.shoot(Player, imagen_bullet2) 
                
                
                if new_bullets:
                    enemy_bullet_list.extend(new_bullets)

            enemy.update_animation()



                



        
        
        for bullet in enemy_bullet_list:
            bullet.update()
        
        for bullet in enemy_bullet_list: 
            if Player.shape.colliderect(bullet.rect):
                damage_amount = 5 
                Player.take_damage(damage_amount)
                bullet.kill() 


        for bullet in enemy_bullet_list:
            for wall in ALL_WALLS:
                 if bullet.rect.colliderect(wall):
                    
                    bullet.delta_x *= -1
                    bullet.delta_y *= -1
                    
                    
                    
                    
                    if bullet.delta_x < 0: 
                        bullet.rect.right = wall.left
                    elif bullet.delta_x > 0: 
                        bullet.rect.left = wall.right
                        
                    if bullet.delta_y < 0: 
                        bullet.rect.bottom = wall.top
                    elif bullet.delta_y > 0: 
                        bullet.rect.top = wall.bottom
                        
                    
                    break
        
        
        
        



        for bullet in enemy_bullet_list:
         bullet.draw(window)
         
        enemy_bullet_list = [bullet for bullet in enemy_bullet_list if not bullet.is_dead] 
    
        
        bullet_list = [bullet for bullet in bullet_list if not bullet.is_dead]
    
         
        for enemy in enemy_list:
            enemy.draw(window, enemy_death_animation)
            

            
        

        
        for bullet in enemy_bullet_list:
         bullet.draw(window)
         
        
        enemy_bullet_list = [bullet for bullet in enemy_bullet_list if not bullet.is_dead] 
        bullet_list = [bullet for bullet in bullet_list if not bullet.is_dead]
        
        
        enemy_list = [enemy for enemy in enemy_list if not enemy.death_animation_finished]
        
        
    
        current_time = pygame.time.get_ticks()
    
        remaining_cooldown = Sword.get_melee_cooldown_time(current_time)
    
   
        indicator_pos = (Player.shape.centerx, Player.shape.centery - 60) 
    
        if remaining_cooldown > 0:
    
         if remaining_cooldown in cooldown_numbers_images:
             num_img = cooldown_numbers_images[remaining_cooldown]
             window.blit(num_img, num_img.get_rect(center=indicator_pos))
    

        elif remaining_cooldown == 0 and Sword.is_attacking_melee == False:
    
         if 'imagen_sword_ready' in locals():
            window.blit(imagen_sword_ready, imagen_sword_ready.get_rect(center=indicator_pos))

        enemy_list = [enemy for enemy in enemy_list if not enemy.death_animation_finished]
        

        
        

        
        if not enemy_list and round_in_progress:
            
            round_in_progress = False
            display_round_start = True
            round_display_timer = MAX_ROUND_DISPLAY_TIME
            
        elif display_round_start:
            
            round_display_timer -= 1
            
            
            if imagen_round_indicator:
                img_rect = imagen_round_indicator.get_rect(center=(constantes.WIDTH_WINDOW // 2, constantes.HEIGHT_WINDOW // 2))
                window.blit(imagen_round_indicator, img_rect)
            
            
            if imagen_round_indicator:
                
                num_x = img_rect.right + 10
                num_y = img_rect.centery - 20 
                draw_number_as_images(window, current_round, num_x, num_y, cooldown_numbers_images)
            else:
                 
                draw_number_as_images(window, current_round, constantes.WIDTH_WINDOW // 2, constantes.HEIGHT_WINDOW // 2, cooldown_numbers_images)


            if round_display_timer <= 0:
                
                display_round_start = False
                current_round += 1
                
                
                enemies_to_spawn += 1 
                
                start_new_round(current_round, enemies_to_spawn, enemy_animation, enemy_list, 
                                constantes.WIDTH_WINDOW, constantes.HEIGHT_WINDOW, 1.0) 
                
                round_in_progress = True



    
    game_over_animation.update()
   
    death_timer += 1 

    
    if death_timer > constantes.DEATH_ANIMATION_DURATION * 5: 
         pass 


    #Draw player
    Player.draw(window)

    

    if not Player.is_dead:
      Player.current_weapon.drawing(window) 

    health_bar_width = 300
    health_bar_height = 20
    health_bar_x = 10  
    health_bar_y = 60  
    
    
    current_health_width = int((Player.salud/ Player.salud_maxima) * health_bar_width)

    
    pygame.draw.rect(window, constantes.ROJO, (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
    
    
    pygame.draw.rect(window, constantes.GREEN, (health_bar_x, health_bar_y, current_health_width, health_bar_height))



    imagen_ammo = imagen_ammo 
    
    
    x_start = constantes.WIDTH_WINDOW - (Shotgun.max_ammo * imagen_ammo.get_width() + (Shotgun.max_ammo - 1) * 5) - 10
    y_pos = 10
    
    
    for i in range(Shotgun.current_ammo):
        x_pos = x_start + (i * imagen_ammo.get_width()) + (i * 5) 
        window.blit(imagen_ammo, (x_pos, y_pos))

     
    if Player.salud <= 0 and not game_over_state:
            game_over_state = True
            


    if not Player.is_dead:
            Player.draw(window)
            Player.current_weapon.drawing(window) 
            
    else: 
            
            game_over_animation.update()
            game_over_animation.draw(window)
            death_timer += 1 
            if death_timer > constantes.DEATH_ANIMATION_DURATION * 5: 
                 running = False
                 












    

        

    
        
            



    pygame.display.update()

pygame.quit()














    

        

    
        
            













