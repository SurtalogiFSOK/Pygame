import pygame, math, random
from pygame.math import Vector2

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

bg = pygame.image.load("SpaceBG.webp")
bg_scaled = pygame.transform.scale(bg, (800, 600))

font = pygame.font.SysFont("", 45)
game_over_font = pygame.font.SysFont("", 80)
restart_font = pygame.font.SysFont("", 35)
score = font.render("Score: ", True, (0,0,0))

Health_Bar_Block = pygame.image.load("Health Bar Horiz. Anim.gif")
health_scale = pygame.transform.scale(Health_Bar_Block, (200 ,75))

player_image = pygame.image.load("Ship.png")
player_image = pygame.transform.rotate(player_image, 280)
scaled_player = pygame.transform.scale(player_image, (90 ,90))

crosshair_image = pygame.image.load("crosshair.png")
ch_scaled = pygame.transform.scale(crosshair_image, (60,40))

bullet_image = pygame.image.load("Bullet.png")
bullet_scaled = pygame.transform.scale(bullet_image, (30, 30))
bullet_center = bullet_scaled.get_rect()

asteroid_image = pygame.image.load("Asteroid 01 - Base.png")
asteroid_scaled = pygame.transform.scale(asteroid_image, (150, 150))

player_pos = x, y = 400, 400
speed = 3
bullet_speed = 8
player_health = 6
max_player_health = 6
last_damage_time = 0
damage_cooldown = 1000
score = 0

particles = []
bullets = []
asteroids = []
last_shoot_time = 0
shoot_cooldown = 500
asteroid_spawn_cooldown = 1000
last_asteroid_spawn = 0


pygame.mouse.set_visible(False)
running = True
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_over:
                # Restart the game
                player_health = max_player_health
                game_over = False
                x, y = 400, 400
                bullets = []
                asteroids = []
                particles = []
                last_shoot_time = 0
                last_asteroid_spawn = 0
            else:
                current_time = pygame.time.get_ticks()
                if current_time - last_shoot_time >= shoot_cooldown:
                    direction  = mouse_pos - Vector2(x, y)
                    if direction.length() > bullet_speed:
                        direction = direction.normalize()
                        bullet_pos = Vector2(x, y)
                        bullets.append({"pos": bullet_pos, "dir": direction})
                        last_shoot_time = current_time

    screen.blit(bg_scaled, (0, 0))
    screen.blit(score, (25, 70))
    
    # Draw horizontal health bar
    health_percentage = max(0, player_health / max_player_health)
    health_bar_width = int(200 * health_percentage)
    health_bar_scaled = pygame.transform.scale(Health_Bar_Block, (health_bar_width, 30))
    screen.blit(health_bar_scaled, (10, 10))
    
    if not game_over:
        # Spawn asteroids
        current_time = pygame.time.get_ticks()
        if current_time - last_asteroid_spawn >= asteroid_spawn_cooldown:
            spawn_pos = random.choice([
                (random.randint(0, 800), -25),  # Top
                (random.randint(0, 800), 625),  # Bottom
                (-25, random.randint(0, 600)),  # Left
                (825, random.randint(0, 600))   # Right
            ])
            # Calculate direction towards player
            direction_to_player = Vector2(x, y) - Vector2(spawn_pos)
            if direction_to_player.length() > 0:
                direction_to_player = direction_to_player.normalize() * 2
            else:
                direction_to_player = Vector2(0, 0)
            asteroids.append({"pos": Vector2(spawn_pos), "dir": direction_to_player, "rotation": 0, "rotation_speed": random.uniform(-5, 5)})
            last_asteroid_spawn = current_time
        
        mouse_pos = pygame.mouse.get_pos()
        
        angle = (360-math.atan2(mouse_pos[1] -y,mouse_pos[0]- x)*180/math.pi) + 350
        rotate_image = pygame.transform.rotate(scaled_player,angle)
        player_rect = rotate_image.get_rect(center=(x,y))
        player_mask = pygame.mask.from_surface(rotate_image)
        screen.blit(rotate_image, player_rect)


        # Update and render asteroids
        for asteroid in asteroids[:]:
            asteroid["pos"] += asteroid["dir"]
            asteroid["rotation"] += asteroid["rotation_speed"]
            
            rotated_asteroid = pygame.transform.rotate(asteroid_scaled, asteroid["rotation"])
            asteroid_rect = rotated_asteroid.get_rect(center=(round(asteroid["pos"].x), round(asteroid["pos"].y)))
            asteroid_mask = pygame.mask.from_surface(rotated_asteroid)
            screen.blit(rotated_asteroid, asteroid_rect)
            
            # Remove asteroids that go off-screen
            if asteroid["pos"].x < -50 or asteroid["pos"].x > 850 or asteroid["pos"].y < -50 or asteroid["pos"].y > 650:
                asteroids.remove(asteroid)
            
            # Collision detection with player ship (pixel-perfect)
            current_time = pygame.time.get_ticks()
            if current_time - last_damage_time >= damage_cooldown:
                if player_rect.colliderect(asteroid_rect):
                    offset = (asteroid_rect.x - player_rect.x, asteroid_rect.y - player_rect.y)
                    try:
                        if player_mask.overlap(asteroid_mask, offset):
                            player_health -= 1
                            last_damage_time = current_time
                            if player_health <= 0:
                                game_over = True
                    except:
                        pass
        
        # Update bullets
        for bullet in bullets[:]:   
            bullet["pos"] += bullet["dir"] * bullet_speed
            
            if bullet["pos"].x < 0 or bullet["pos"].x > 800 or bullet["pos"].y < 0 or bullet["pos"].y > 600:
                bullets.remove(bullet)
                continue
            
            bullet_center.center = (round(bullet["pos"].x), round(bullet["pos"].y))
            bullet_angle = (360 - math.atan2(bullet["dir"].y, bullet["dir"].x) * 180 / math.pi) + 455
            rotated_bullet = pygame.transform.rotate(bullet_scaled, bullet_angle)
            bullet_rect = rotated_bullet.get_rect(center=bullet_center.center)
            screen.blit(rotated_bullet, bullet_rect)
        
        # Collision detection - bullets vs asteroids (using mask for pixel-perfect detection)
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
                            # explosion particles
                            if asteroid in asteroids:
                                for _ in range(8):
                                    particle_dir = Vector2(random.uniform(-3, 3), random.uniform(-3, 3))
                                    particles.append({
                                        "pos": asteroid["pos"].copy(),
                                        "dir": particle_dir,
                                        "lifetime": 60,
                                        "max_lifetime": 60
                                    })
                                asteroids.remove(asteroid)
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

        # Explosion effects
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

        # Crosshair
        mouse_pos = pygame.mouse.get_pos()
        ch_rect = ch_scaled.get_rect(center=mouse_pos)
        screen.blit(ch_scaled, ch_rect)
    
    else:
        # Death screen
        game_over_text = game_over_font.render("GAME OVER", True, (255, 0, 0))
        restart_text = restart_font.render("Click to Restart", True, (255, 255, 255))
        
        game_over_rect = game_over_text.get_rect(center=(400, 250))
        restart_rect = restart_text.get_rect(center=(400, 350))
        
        screen.blit(game_over_text, game_over_rect)
        screen.blit(restart_text, restart_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
