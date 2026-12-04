# Pioneer Clicker, Step 2: Put Pete on the Screen
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 1.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("JARIC Beer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48   # NEW
small_font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load and smoothly scale images while preserving their shapes.
click_img = pygame.image.load("pete.png").convert_alpha()                       # NEW
click_img = pygame.transform.smoothscale(click_img, (145, 350))         # NEW
logo_img = pygame.image.load("Store.png").convert_alpha()                       # NEW
logo_img = pygame.transform.smoothscale(logo_img, (220, 147))         # NEW
# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(midtop=(300, 20))    # NEW: Pete sits near the top
logo_rect = logo_img.get_rect(midbottom=(300, 690))     # NEW: logo sits below the text
# === GAME VARIABLES ===
score = 0     # How many points the player has earned               # NEW
ppc = 1       # Points Per Click, how much each click is worth      # NEW
cost = 50    # How much the next upgrade costs                     # NEW
upgrades_purchased = 0

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:                    # NEW
            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):                  # NEW
                score = score + ppc          # NEW: reward the player with ppc points

             # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(event.pos) and score >= cost:   # NEW
                score = score - cost         # NEW: pay the cost
                ppc = int(ppc * 2)               # NEW: each click is now worth one more point
                cost = int(cost * 1.2)
                upgrades_purchased = upgrades_purchased + 1

                if upgrades_purchased >= 30:
                    running = False
    
    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((151, 50, 15))

    # The beer is the main click target.
    screen.blit(click_img, click_rect)

    # Draw the stats below the beer.
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    ppc_text = font.render(f"PPC: {ppc}", True, (0, 0, 0))
    cost_text = font.render(f"Upgrade: {cost}", True, (0, 0, 0))
    upgrades_text = small_font.render(f"Beers consumed: {upgrades_purchased}/30", True, (0, 0, 0))

    screen.blit(score_text, score_text.get_rect(centerx=300, top=390))
    screen.blit(ppc_text, ppc_text.get_rect(centerx=300, top=438))
    screen.blit(cost_text, cost_text.get_rect(centerx=300, top=486))
    screen.blit(upgrades_text, upgrades_text.get_rect(centerx=300, top=530))

    # The Store only appears once the player has enough points.
    if score >= cost:
        screen.blit(logo_img, logo_rect)

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 4 -----