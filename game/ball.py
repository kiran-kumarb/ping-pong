import pygame
import random

import pygame
import random

# Initialize mixer
pygame.mixer.init()

# Load sounds
hit_sound = pygame.mixer.Sound("assets/hit.wav")      # Paddle hit
bounce_sound = pygame.mixer.Sound("assets/bounce.wav") # Wall bounce
score_sound = pygame.mixer.Sound("assets/score.wav")   # Scoring

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, player=None, ai=None):
        """Move the ball and immediately check for collisions."""
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            bounce_sound.play()  # 👈 play wall bounce sound

        # Paddle collisions
        if player and self.rect().colliderect(player.rect()):
            self.x = player.x + player.width
            self.velocity_x *= -1
            hit_sound.play()  # 👈 paddle hit sound

        elif ai and self.rect().colliderect(ai.rect()):
            self.x = ai.x - self.width
            self.velocity_x *= -1
            hit_sound.play()  # 👈 paddle hit sound



    def check_collision(self, player, ai):
        if self.rect().colliderect(player.rect()) or self.rect().colliderect(ai.rect()):
            self.velocity_x *= -1

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        score_sound.play()  # 👈 play scoring sound


    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
