import pygame, math, random, sys;
from pygame.math import Vector2

pygame.init()
pygame.mixer.init()

font_used = pygame.font.Font("mokoto.regular.ttf", 32)
small_font = pygame.font.Font("mokoto.regular.ttf", 24)

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

bg = pygame.image.load("SpaceBG.webp")
bg_scaled = pygame.transform.scale(bg, (800, 600))

score = font_used.render("Score: ", True, (255,255,255))

Health_Bar_Block = pygame.image.load("Health Bar Horiz. Anim.gif")
health_scale = pygame.transform.scale(Health_Bar_Block, (200 ,75))

player_image = pygame.image.load("Ship.png")
player_image = pygame.transform.rotate(player_image, 280)
scaled_player = pygame.transform.scale(player_image, (90 ,90))

crosshair_image = pygame.image.load("crosshair.png")
ch_scaled = pygame.transform.scale(crosshair_image, (60,40))

heal_image = pygame.image.load("heal.png")
heal_scaled = pygame.transform.scale(heal_image, (70, 70))
heal_mask = pygame.mask.from_surface(heal_scaled)

fast_attack_image = pygame.image.load("fast attack.png")
fast_attack_scaled = pygame.transform.scale(fast_attack_image, (100, 100))

shield_image = pygame.image.load("shield.png")
shield_scaled = pygame.transform.scale(shield_image, (100, 100))

fast_attack_mask = pygame.mask.from_surface(fast_attack_scaled)
shield_mask = pygame.mask.from_surface(shield_scaled)

laser_sound = pygame.mixer.Sound("laser_2.wav")
powerup_sound = pygame.mixer.Sound("powerup_4.wav")
asteroid_explosion_sound = pygame.mixer.Sound("explosion_2.wav")
death_sound = pygame.mixer.Sound("explosion_5.wav")

bullet_image = pygame.image.load("Bullet.png")
bullet_scaled = pygame.transform.scale(bullet_image, (30, 30))
bullet_center = bullet_scaled.get_rect()

asteroid_image = pygame.image.load("Asteroid 01 - Base.png")
asteroid_scaled = pygame.transform.scale(asteroid_image, (150, 150))

game_over_text = font_used.render("GAME OVER", True, (255, 255, 255))
restart_text = font_used.render("Click to Restart", True, (255, 255, 255))
exit_text = font_used.render("Exit to Menu", True, (255, 255, 255))

# Menu texts
title_text = font_used.render("Space Shooter", True, (106, 13, 173))
title_scaled = pygame.transform.scale(title_text, (400, 100))
start_text = font_used.render("Start Game", True, (255, 255, 255))
about_text = font_used.render("About", True, (255, 255, 255))
quit_text = font_used.render("Quit", True, (255, 255, 255))

# About texts
about_title = font_used.render("About Space Shooter", True, (255, 255, 255))
about_desc1 = small_font.render("Survive in space by dodging asteroids or by", True, (255, 255, 255))
about_desc2 = small_font.render("Destroying incoming asteroids to earn points.", True, (255, 255, 255))
about_desc3 = small_font.render("As your score rises, asteroids get faster.", True, (255, 255, 255))
about_desc4 = small_font.render("W, A, S, D to move. ", True, (255, 255, 255))
about_desc5 = small_font.render("Left click to shoot.", True, (255, 255, 255))
back_text = small_font.render("Back to Menu", True, (255, 255, 255))

# States
MENU = "menu"
PLAYING = "playing"
GAME_OVER = "game_over"
ABOUT = "about"
state = MENU

def reset_game():
    global player_pos, x, y, player_health, score_int, particles, bullets, asteroids, last_shoot_time, last_asteroid_spawn, asteroid_speed, asteroid_spawn_cooldown, power_ups, fast_attack_end_time, shield_end_time, notifications, asteroid_destroyed_count, next_power_spawn, game_over_delay_end_time
    player_pos = x, y = 400, 400
    player_health = 5
    score_int = 0
    particles = []
    bullets = []
    asteroids = []
    last_shoot_time = 0
    last_asteroid_spawn = 0
    asteroid_speed = 3
    asteroid_spawn_cooldown = 1000
    power_ups = []
    fast_attack_end_time = 0
    shield_end_time = 0
    notifications = []
    asteroid_destroyed_count = 0
    next_power_spawn = 5
    game_over_delay_end_time = 0



player_pos = x, y = 400, 400
speed = 4
bullet_speed = 8
player_health = 5
max_player_health = 5
last_damage_time = 0
damage_cooldown = 1000
score_int = 0

particles = []
bullets = []
asteroids = []
notifications = []
power_ups = []

asteroid_destroyed_count = 0
next_power_spawn = 5
last_shoot_time = 0
shoot_cooldown = 500
asteroid_spawn_cooldown = 1000
last_asteroid_spawn = 0
asteroid_speed = 3
last_power_spawn = 0
fast_attack_end_time = 0
shield_end_time = 0
game_over_delay_end_time = 0

pygame.mixer.music.load("loading.wav")
pygame.mixer.music.play(-1)

pygame.mouse.set_visible(True)
running = True
while running:
    current_time = pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if state == MENU:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                start_rect = start_text.get_rect(center=(400, 300))
                about_rect = about_text.get_rect(center=(400, 350))
                quit_rect = quit_text.get_rect(center=(400, 400))
                if start_rect.collidepoint(mouse_pos):
                    reset_game()
                    state = PLAYING
                    pygame.mouse.set_visible(False)
                elif about_rect.collidepoint(mouse_pos):
                    state = ABOUT
                    pygame.mouse.set_visible(True)
                elif quit_rect.collidepoint(mouse_pos):
                    running = False

        elif state == PLAYING:
            pass

        elif state == GAME_OVER:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if current_time < game_over_delay_end_time:
                    continue
                mouse_pos = pygame.mouse.get_pos()
                restart_rect = restart_text.get_rect(center=(400, 330))
                exit_rect = exit_text.get_rect(center=(400, 400))
                if restart_rect.collidepoint(mouse_pos):
                    reset_game()
                    state = PLAYING
                    pygame.mouse.set_visible(False)
                elif exit_rect.collidepoint(mouse_pos):
                    state = MENU
                    pygame.mouse.set_visible(True)

        elif state == ABOUT:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                back_rect = back_text.get_rect(center=(400, 450))
                if back_rect.collidepoint(mouse_pos):
                    state = MENU
                    pygame.mouse.set_visible(True)

    if state == PLAYING and pygame.mouse.get_pressed()[0]:
        effective_cooldown = shoot_cooldown // 3 if current_time < fast_attack_end_time else shoot_cooldown
        if current_time - last_shoot_time >= effective_cooldown:
            mouse_pos = pygame.mouse.get_pos()
            direction = mouse_pos - Vector2(x, y)
            if direction.length() > bullet_speed:
                direction = direction.normalize()
                bullet_pos = Vector2(x, y)
                bullet_speed_current = 16 if current_time < fast_attack_end_time else 8
                bullets.append({"pos": bullet_pos, "dir": direction, "speed": bullet_speed_current})
                laser_sound.play()
                last_shoot_time = current_time

    screen.blit(bg_scaled, (0, 0))

    if state == MENU:
        title_rect = title_scaled.get_rect(center=(400, 140))
        screen.blit(title_scaled, title_rect)
        start_rect = start_text.get_rect(center=(400, 300))
        screen.blit(start_text, start_rect)
        about_rect = about_text.get_rect(center=(400, 350))
        screen.blit(about_text, about_rect)
        quit_rect = quit_text.get_rect(center=(400, 400))
        screen.blit(quit_text, quit_rect)
    elif state == PLAYING:
        mouse_pos = pygame.mouse.get_pos()

        if score_int == 2500:
            asteroid_speed = 6
            asteroid_spawn_cooldown = 800
            bullet_speed = 10
            
        elif score_int == 5000:
            asteroid_speed = 8 
            asteroid_spawn_cooldown = 500
            shoot_cooldown = 300    
            
    
        
    
    if state == PLAYING:
    # Spawn asteroids
        current_time = pygame.time.get_ticks()
        if current_time - last_asteroid_spawn >= asteroid_spawn_cooldown:
            spawn_pos = random.choice([
                (random.randint(0, 800), -25),  # Top
                (random.randint(0, 800), 625),  # Bottom
                (-25, random.randint(0, 600)),  # Left
                (825, random.randint(0, 600))   # Right
            ])
            
            direction_to_player = Vector2(x, y) - Vector2(spawn_pos)
            if direction_to_player.length() > 0:
                direction_to_player = direction_to_player.normalize() * asteroid_speed
            else:
                direction_to_player = Vector2(0, 0)
            asteroids.append({"pos": Vector2(spawn_pos), "dir": direction_to_player, "rotation": 0, "rotation_speed": random.uniform(-5, 5)})
            last_asteroid_spawn = current_time
        
        # Spawn power-ups
        if asteroid_destroyed_count >= next_power_spawn and len(power_ups) < 2:
            power_pos = (random.randint(50, 750), random.randint(50, 550))
            power_type = random.choice(["heal", "fast_attack", "shield"])
            power_ups.append({"pos": Vector2(power_pos), "spawn_time": current_time, "type": power_type})
            next_power_spawn += 5
        
        
        
        angle = (360-math.atan2(mouse_pos[1] -y,mouse_pos[0]- x)*180/math.pi) + 350
        rotate_image = pygame.transform.rotate(scaled_player,angle)
        player_rect = rotate_image.get_rect(center=(x,y))
        player_mask = pygame.mask.from_surface(rotate_image)
        screen.blit(rotate_image, player_rect)

        for asteroid in asteroids[:]:
            asteroid["pos"] += asteroid["dir"]
            asteroid["rotation"] += asteroid["rotation_speed"]
            
            rotated_asteroid = pygame.transform.rotate(asteroid_scaled, asteroid["rotation"])
            asteroid_rect = rotated_asteroid.get_rect(center=(round(asteroid["pos"].x), round(asteroid["pos"].y)))
            asteroid_mask = pygame.mask.from_surface(rotated_asteroid)
            screen.blit(rotated_asteroid, asteroid_rect)
            
            if asteroid["pos"].x < -50 or asteroid["pos"].x > 850 or asteroid["pos"].y < -50 or asteroid["pos"].y > 650:
                asteroids.remove(asteroid)
            
            current_time = pygame.time.get_ticks()
            if current_time - last_damage_time >= damage_cooldown and current_time > shield_end_time:
                if player_rect.colliderect(asteroid_rect):
                    offset = (asteroid_rect.x - player_rect.x, asteroid_rect.y - player_rect.y)
                    try:
                        if player_mask.overlap(asteroid_mask, offset):
                            player_health -= 1
                            last_damage_time = current_time
                    except:
                        pass
        
        for power_up in power_ups[:]:
            elapsed = current_time - power_up["spawn_time"]
            if elapsed > 6000:
                power_ups.remove(power_up)
                continue
            if power_up["type"] == "heal":
                image = heal_scaled
                mask = heal_mask
            elif power_up["type"] == "fast_attack":
                image = fast_attack_scaled
                mask = fast_attack_mask
            elif power_up["type"] == "shield":
                image = shield_scaled
                mask = shield_mask
            rect = image.get_rect(center=(round(power_up["pos"].x), round(power_up["pos"].y)))
            screen.blit(image, rect)
            # Timer text
            remaining = int((6000 - elapsed) / 1000) + 1
            timer_text = small_font.render(str(remaining), True, (255, 255, 255))
            text_rect = timer_text.get_rect(center=(rect.centerx, rect.top - 15))
            screen.blit(timer_text, text_rect)
            if player_rect.colliderect(rect):
                offset = (rect.x - player_rect.x, rect.y - player_rect.y)
                try:
                    if player_mask.overlap(mask, offset):
                        if power_up["type"] == "heal" and player_health < max_player_health:
                            player_health += 1
                            notifications.append({"text": "Health +1", "pos": Vector2(power_up["pos"]), "lifetime": 120})
                        elif power_up["type"] == "fast_attack":
                            fast_attack_end_time = current_time + 8000
                            notifications.append({"text": "Fast Attack!", "pos": Vector2(power_up["pos"]), "lifetime": 120})
                        elif power_up["type"] == "shield":
                            shield_end_time = current_time + 6000
                            notifications.append({"text": "Shield!", "pos": Vector2(power_up["pos"]), "lifetime": 120})
                        powerup_sound.play()
                        power_ups.remove(power_up)
                except:
                    pass
        
        for bullet in bullets[:]:   
            bullet["pos"] += bullet["dir"] * bullet["speed"]
            
            if bullet["pos"].x < 0 or bullet["pos"].x > 800 or bullet["pos"].y < 0 or bullet["pos"].y > 600:
                bullets.remove(bullet)
                continue
            
            bullet_center.center = (round(bullet["pos"].x), round(bullet["pos"].y))
            bullet_angle = (360 - math.atan2(bullet["dir"].y, bullet["dir"].x) * 180 / math.pi) + 455
            rotated_bullet = pygame.transform.rotate(bullet_scaled, bullet_angle)
            bullet_rect = rotated_bullet.get_rect(center=bullet_center.center)
            screen.blit(rotated_bullet, bullet_rect)
        
    
        for bullet in bullets[:]:
            bullet_center.center = (round(bullet["pos"].x), round(bullet["pos"].y))
            bullet_angle = (360 - math.atan2(bullet["dir"].y, bullet["dir"].x) * 180 / math.pi) + 455
            rotated_bullet = pygame.transform.rotate(bullet_scaled, bullet_angle)
            bullet_rect = rotated_bullet.get_rect(center=bullet_center.center)
            bullet_mask = pygame.mask.from_surface(rotated_bullet)
            
            for asteroid in asteroids[:]:
                asteroid_rect = asteroid_scaled.get_rect(center=(round(asteroid["pos"].x), round(asteroid["pos"].y)))
                asteroid_mask = pygame.mask.from_surface(asteroid_scaled)
                

                if bullet_rect.colliderect(asteroid_rect):

                    offset = (asteroid_rect.x - bullet_rect.x, asteroid_rect.y - bullet_rect.y)
                    try:
                        if bullet_mask.overlap(asteroid_mask, offset):

                            if asteroid in asteroids:
                                for _ in range(8):
                                    particle_dir = Vector2(random.uniform(-3, 3), random.uniform(-3, 3))
                                    particles.append({
                                        "pos": asteroid["pos"].copy(),
                                        "dir": particle_dir,
                                        "lifetime": 60,
                                        "max_lifetime": 60
                                    })
                                score_int += 100
                                asteroid_explosion_sound.play()
                                asteroids.remove(asteroid)
                                asteroid_destroyed_count += 1
                            if bullet in bullets:
                                bullets.remove(bullet)
                            break
                    except:
                        pass
        

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:    x -= speed
        if keys[pygame.K_d]:    x += speed
        if keys[pygame.K_w]:    y -= speed
        if keys[pygame.K_s]:    y += speed

        x = max(45, min(x, 755))
        y = max(45, min(y, 555))


        for particle in particles[:]:
            particle["pos"] += particle["dir"]
            particle["lifetime"] -= 1
            
            alpha = int(255 * (particle["lifetime"] / particle["max_lifetime"]))
            
            particle_surface = pygame.Surface((10, 10), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, (255, 165, 0, alpha), (5, 5), 5)
            
            particle_rect = particle_surface.get_rect(center=(round(particle["pos"].x), round(particle["pos"].y)))
            screen.blit(particle_surface, particle_rect)
            
            if particle["lifetime"] <= 0:
                particles.remove(particle)
        
        for notification in notifications[:]:
            notification["lifetime"] -= 1
            if notification["lifetime"] <= 0:
                notifications.remove(notification)
                continue
            text_surface = small_font.render(notification["text"], True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(round(notification["pos"].x), round(notification["pos"].y)))
            screen.blit(text_surface, text_rect)
            notification["pos"].y -= 1  # move up slightly
        
        if player_health <= 0:
            if state != GAME_OVER:
                death_sound.play()
            state = GAME_OVER
            pygame.mouse.set_visible(True)
            game_over_delay_end_time = current_time + 1000

        # health bar
        pygame.draw.rect(screen, (255, 50, 50), (10, 10, 300, 40), border_radius=10)  

        health_percentage = max(0, player_health / max_player_health)
        health_bar_width = int(300 * health_percentage)
        pygame.draw.rect(screen, (0, 255, 0), (10, 10, health_bar_width, 40), border_radius=10)

        player_health_text = font_used.render(str(player_health), True, (255, 255, 255))
        screen.blit(player_health_text, (320, 15))


        # Score
        score_score = font_used.render(str(score_int),True, (255,255,255))
        screen.blit(score_score,(150, 60))
        screen.blit(score,(30, 60))

        # Active power-ups
        if current_time < fast_attack_end_time:
            remaining = int((fast_attack_end_time - current_time) / 1000) + 1
            screen.blit(fast_attack_scaled, (700, 50))
            time_text = small_font.render(str(remaining), True, (255, 255, 255))
            screen.blit(time_text, (735, 155))
        if current_time < shield_end_time:
            remaining = int((shield_end_time - current_time) / 1000) + 1
            screen.blit(shield_scaled, (700, 200))
            time_text = small_font.render(str(remaining), True, (255, 255, 255))
            screen.blit(time_text, (735, 305))

    elif state == GAME_OVER:         
        asteroids.clear() 
        bullets.clear()

        pygame.draw.rect(screen, (65, 65, 65), (250, 200, 300, 280), border_radius=10)
        restart_text_rect = restart_text.get_rect(center=(400, 340))
        game_over_text_rect = game_over_text.get_rect(center=(400,220))
        final_score_text = font_used.render(f"Final Score: {score_int}", True, (255,255,255))
        final_score_rect = final_score_text.get_rect(center=(400, 280))
        exit_text_rect = exit_text.get_rect(center=(400, 420))

        screen.blit(game_over_text, game_over_text_rect)
        screen.blit(final_score_text, final_score_rect)
        screen.blit(restart_text, restart_text_rect)
        screen.blit(exit_text, exit_text_rect)
    elif state == ABOUT:
        pygame.draw.rect(screen, (65, 65, 65), (100, 150, 600, 340), border_radius=10)
        about_title_rect = about_title.get_rect(center=(400, 190))
        screen.blit(about_title, about_title_rect)
        about_desc1_rect = about_desc1.get_rect(center=(400, 225))
        screen.blit(about_desc1, about_desc1_rect)
        about_desc2_rect = about_desc2.get_rect(center=(400, 255))
        screen.blit(about_desc2, about_desc2_rect)
        about_desc3_rect = about_desc3.get_rect(center=(400, 285))
        screen.blit(about_desc3, about_desc3_rect)
        about_desc4_rect = about_desc4.get_rect(center=(400, 315))
        screen.blit(about_desc4, about_desc4_rect)
        about_desc5_rect = about_desc5.get_rect(center=(400, 345))
        screen.blit(about_desc5, about_desc5_rect)
        back_rect = back_text.get_rect(center=(400, 450))
        screen.blit(back_text, back_rect)

    if state == PLAYING:
        ch_rect = ch_scaled.get_rect(center=pygame.mouse.get_pos())
        screen.blit(ch_scaled, ch_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()