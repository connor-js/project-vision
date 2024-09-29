import sys
import pygame
from pygame.locals import *
from PIL import ImageFont  # Not used, consider removing if unnecessary

from time import sleep
from button import Button
pygame.init()

def get_font(size):  # Returns Arial in the desired size
    return pygame.font.SysFont("Arial", size)

def get_fitting_font(text, font_name, area_rect, max_font_size=100, min_font_size=10):
    font_size = max_font_size
    while font_size >= min_font_size:
        font = pygame.font.Font(font_name, font_size)
        wrapped_lines = wrap_text(text, font, area_rect.width)
        line_height = font.get_linesize()
        total_height = line_height * len(wrapped_lines)
        if total_height <= area_rect.height:
            return font
        font_size -= 1
    return pygame.font.Font(font_name, min_font_size)  # Fallback to minimum font size

def wrap_text(text, font, max_width):
    words = text.split(' ')
    lines = []
    current_line = ""

    for word in words:
        # Check if adding this word to the current line would exceed the width
        test_line = current_line + word + " "
        line_width, _ = font.size(test_line)

        if line_width <= max_width:
            current_line = test_line
        else:
            if current_line:  # Avoid adding empty lines
                lines.append(current_line.strip())  # Add current line and reset
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())  # Add the last line
    return lines

# TODO: Complete scenario screen!!!
def scenarioScreen(mainScreen):
    mainScreen.fill("Black")
    text_area = pygame.Rect(75, 65, 1140, 590)
    text = "put text here sfh w aiff oafh afiefh dj jfah ifeifa ai dsjfh ajfie fe ifai feif iafe ifjiafia kdfjjej ijaifj ieaj feiajf"

    font = get_fitting_font(text, None, text_area)
    clock = pygame.time.Clock()  # Initialize clock for frame rate control

    # Main code for drawing elements goes here.
    while True:
        clock.tick(60)  # Limit to 60 FPS

        # Handle events first
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                scenarioMousePosition = pygame.mouse.get_pos()
                if nextButton.checkForInput(scenarioMousePosition):
                    drawingCanvasScreen()

        # Get mouse position
        scenarioMousePosition = pygame.mouse.get_pos()

        # Fill background and draw rectangles
        mainScreen.fill("Black")
        pygame.draw.rect(mainScreen, (160, 255, 230), (70, 60, 1150, 600))
        pygame.draw.rect(mainScreen, (0, 76, 100), (450, 15, 380, 125))

        # Wrap and render text
        wrapped_lines = wrap_text(text, font, text_area.width)

        y_offset = text_area.top
        for line in wrapped_lines:
            text_surface = font.render(line, True, (0, 0, 0))
            mainScreen.blit(text_surface, (text_area.left, y_offset))
            y_offset += font.get_linesize()  # Move down by the line height

            # Stop drawing if we exceed the area height
            if y_offset > text_area.bottom:
                break

        # Render "Scenario" text
        scenarioText = get_font(100).render("Scenario", True, "#b68f40")
        scenarioRect = scenarioText.get_rect(center=(640, 70))
        mainScreen.blit(scenarioText, scenarioRect)

        # Create and update the next button
        nextButton = Button(image=pygame.image.load("PlayRect.png"), pos=(640, 630),
                            text_input="PLAY", font=get_font(75), base_color="#d7fcd4", hovering_color="White")
        nextButton.changeColor(scenarioMousePosition)
        nextButton.update(mainScreen)

        pygame.display.update()

if __name__ == '__main__':
    screen = pygame.display.set_mode((1280, 720))
    scenarioScreen(screen)
