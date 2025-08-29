import pygame
import random
import sys

# Inisialisasi pygame
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Coco War Game")

# Load background
background = pygame.image.load("bg.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Load karakter kucing
player_img = pygame.image.load("coco.jpg")  # pastikan ada gambar cat.png
player_img = pygame.transform.scale(player_img, (60, 60))
player_x, player_y = 100, HEIGHT - 120
player_y_change = 0
is_jumping = False
jump_speed = -15
gravity = 1
player_hp = 3

# Peluru player
bullets = []

# Musuh
enemy_img = pygame.image.load("musuh.jpg")  # pastikan ada gambar enemy.png
enemy_img = pygame.transform.scale(enemy_img, (60, 60))
enemies = []
enemy_bullets = []

# Font Supreme Spike
font_path = "SupremeSpike.ttf"  # pastikan font ini ada di folder project
font = pygame.font.Font(font_path, 36)
big_font = pygame.font.Font(font_path, 72)

# Fungsi render teks dengan stroke
def render_text(text, font, text_col, stroke_col, stroke_width):
    base = font.render(text, True, text_col)
    size = base.get_size()
    img = pygame.Surface((size[0] + 2 * stroke_width, size[1] + 2 * stroke_width), pygame.SRCALPHA)

    # Stroke
    for x in range(-stroke_width, stroke_width + 1):
        for y in range(-stroke_width, stroke_width + 1):
            if x == 0 and y == 0:
                continue
            img.blit(font.render(text, True, stroke_col), (x + stroke_width, y + stroke_width))

    # Teks utama
    img.blit(base, (stroke_width, stroke_width))
    return img

# Spawn musuh
def spawn_enemy():
    enemy_x = WIDTH
    enemy_y = HEIGHT - 120
    enemies.append([enemy_x, enemy_y])

# Game loop
clock = pygame.time.Clock()
running = True
game_over = False
enemy_timer = 0

while running:
    clock.tick(60)
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Kontrol player
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_jumping and not game_over:
                is_jumping = True
                player_y_change = jump_speed
            if event.key == pygame.K_RETURN and not game_over:
                bullets.append([player_x + 60, player_y + 20])
            if event.key == pygame.K_r and game_over:  # restart game
                game_over = False
                player_hp = 3
                enemies.clear()
                bullets.clear()
                enemy_bullets.clear()
                player_x, player_y = 100, HEIGHT - 120

    if not game_over:
        # Gerakan player (lompat)
        if is_jumping:
            player_y += player_y_change
            player_y_change += gravity
            if player_y >= HEIGHT - 120:
                player_y = HEIGHT - 120
                is_jumping = False

        # Gambar player
        screen.blit(player_img, (player_x, player_y))

        # Gerakan peluru player
        for bullet in bullets[:]:
            bullet[0] += 10
            pygame.draw.rect(screen, (255, 255, 0), (bullet[0], bullet[1], 10, 5))
            if bullet[0] > WIDTH:
                bullets.remove(bullet)

        # Spawn musuh
        enemy_timer += 1
        if enemy_timer > 90:
            spawn_enemy()
            enemy_timer = 0

        # Gerakan musuh
        for enemy in enemies[:]:
            enemy[0] -= 3
            screen.blit(enemy_img, (enemy[0], enemy[1]))

            # Musuh menembak
            if random.randint(1, 100) == 1:
                enemy_bullets.append([enemy[0], enemy[1] + 20])

            # Kena peluru player
            for bullet in bullets[:]:
                if bullet[0] in range(enemy[0], enemy[0] + 60) and bullet[1] in range(enemy[1], enemy[1] + 60):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    break

            if enemy[0] < -60:
                enemies.remove(enemy)

        # Gerakan peluru musuh
        for e_bullet in enemy_bullets[:]:
            e_bullet[0] -= 7
            pygame.draw.rect(screen, (255, 0, 0), (e_bullet[0], e_bullet[1], 10, 5))

            # Cek tabrakan dengan player
            if (player_x < e_bullet[0] < player_x + 60) and (player_y < e_bullet[1] < player_y + 60):
                player_hp -= 1
                enemy_bullets.remove(e_bullet)
                if player_hp <= 0:
                    game_over = True

            if e_bullet[0] < 0:
                enemy_bullets.remove(e_bullet)

        # Tampilkan HP
        hp_text = render_text(f"HP: {player_hp}", font, (0, 0, 0), (255, 255, 255), 3)
        screen.blit(hp_text, (10, 10))

    else:
        game_over_text = render_text("GAME OVER", big_font, (0, 0, 0), (255, 255, 255), 4)
        restart_text = render_text("Press R to Restart", font, (0, 0, 0), (255, 255, 255), 3)
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 100))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50))

    pygame.display.update()

pygame.quit()
sys.exit()
