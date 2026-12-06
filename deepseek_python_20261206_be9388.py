import pygame
import sys
import time
import traceback
import math
import keyboard  # pip install keyboard
import ctypes
import os

# --- Настройки ---
FPS = 60
DURATION = 99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999.0  # Секунд до закрытия

RAINBOW = [
    (255, 0, 0), (255, 127, 0), (255, 255, 0), (0, 255, 0), 
    (0, 255, 255), (0, 0, 255), (139, 0, 255), (255, 0, 255)
]

GLYPHS = {
    "А": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "Б": ["11111", "10000", "11110", "10001", "10001", "10001", "11110"],
    "В": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "Г": ["11111", "10000", "10000", "10000", "10000", "10000", "10000"],
    "Д": ["01110", "01010", "01010", "01010", "11011", "11111", "10001"],
    "Е": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "Ё": ["10101", "11111", "10000", "11110", "10000", "10000", "11111"],
    "Ж": ["10101", "10101", "10101", "11111", "10101", "10101", "10101"],
    "З": ["11110", "10001", "00001", "01110", "00001", "10001", "11110"],
    "И": ["10001", "10011", "10101", "11001", "10001", "10001", "10001"],
    "Й": ["01010", "10001", "10011", "10101", "11001", "10001", "10001"],
    "К": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "Л": ["00111", "01001", "01001", "01001", "01001", "01001", "10001"],
    "М": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "Н": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "О": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "П": ["11111", "10001", "10001", "10001", "10001", "10001", "10001"],
    "Р": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "С": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "Т": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "У": ["10001", "10001", "10001", "01111", "00001", "10010", "01100"],
    "Ф": ["00100", "01110", "10101", "10101", "10101", "01110", "00100"],
    "Х": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Ц": ["10010", "10010", "10010", "10010", "10010", "11111", "00001"],
    "Ч": ["10001", "10001", "10001", "01111", "00001", "00001", "00001"],
    "Ш": ["10101", "10101", "10101", "10101", "10101", "10101", "11111"],
    "Щ": ["10101", "10101", "10101", "10101", "10101", "11111", "00001"],
    "Ъ": ["11000", "01000", "01000", "01110", "01001", "01001", "01110"],
    "Ы": ["10001", "10001", "10001", "11001", "10101", "10101", "11001"],
    "Ь": ["10000", "10000", "10000", "11110", "10001", "10001", "11110"],
    "Э": ["01110", "10001", "00001", "01111", "00001", "10001", "01110"],
    "Ю": ["10010", "10101", "10101", "11101", "10101", "10101", "10010"],
    "Я": ["01111", "10001", "10001", "01111", "00101", "01001", "10001"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
}

TEXT = "ИДИ НАХУЙ"

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        return False

def lerp_color(c1, c2, t):
    t = max(0.0, min(1.0, t))
    r = min(255, max(0, int(round(c1[0] + (c2[0] - c1[0]) * t))))
    g = min(255, max(0, int(round(c1[1] + (c2[1] - c1[1]) * t))))
    b = min(255, max(0, int(round(c1[2] + (c2[2] - c1[2]) * t))))
    return (r, g, b)

def get_smooth_color(offset):
    colors_count = len(RAINBOW)
    offset = offset % colors_count
    index = int(offset)
    next_index = (index + 1) % colors_count
    t = offset - index
    return lerp_color(RAINBOW[index], RAINBOW[next_index], t)

def set_always_on_top():
    hwnd = pygame.display.get_wm_info()["window"]
    ctypes.windll.user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0002 | 0x0001)

def main():
    pygame.init()
    
    info = pygame.display.Info()
    SCREEN_WIDTH = info.current_w
    SCREEN_HEIGHT = info.current_h
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
    pygame.display.set_caption("ASCII Art")
    clock = pygame.time.Clock()
    
    set_always_on_top()
    
    if is_admin():
        print("Права администратора получены. Блокировка клавиатуры активна.")
    else:
        print("ВНИМАНИЕ: Нет прав администратора. Некоторые клавиши могут не блокироваться.")

    # Блокировка клавиатуры
    try:
        keyboard.block_key('alt')
        keyboard.block_key('tab')
        keyboard.block_key('windows')
        keyboard.block_key('esc')
        keyboard.block_key('f4')
        # Глушим вообще все клавиши
        keyboard.hook(lambda e: True)
    except Exception as e:
        print(f"Не удалось заблокировать клавиатуру: {e}")

    target_width = SCREEN_WIDTH * 0.7
    num_chars = len(TEXT)
    total_cols = num_chars * 5 + (num_chars - 1) * 3
    
    BLOCK_SIZE = int(target_width / total_cols)
    if BLOCK_SIZE < 5: BLOCK_SIZE = 5
    BLOCK_GAP = max(1, int(BLOCK_SIZE * 0.2))
    
    text_width = num_chars * (5 * (BLOCK_SIZE + BLOCK_GAP)) + (num_chars - 1) * (BLOCK_SIZE + BLOCK_GAP) * 2
    text_height = 7 * (BLOCK_SIZE + BLOCK_GAP)
    
    start_x = (SCREEN_WIDTH - text_width) // 2
    start_y = (SCREEN_HEIGHT - text_height) // 2 - (SCREEN_HEIGHT // 10)
    
    start_time = time.time()
    running = True
    
    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pass
                elif event.type == pygame.KEYDOWN:
                    pass
                    
            if time.time() - start_time > DURATION:
                running = False
                
            screen.fill((0, 0, 0))
            
            current_x = start_x
            for char in TEXT:
                glyph = GLYPHS.get(char, GLYPHS[" "])
                for row_idx, row in enumerate(glyph):
                    for col_idx, pixel in enumerate(row):
                        if pixel == "1":
                            px = current_x + col_idx * (BLOCK_SIZE + BLOCK_GAP)
                            py = start_y + row_idx * (BLOCK_SIZE + BLOCK_GAP)
                            
                            wave = math.sin((px * 0.015) + (py * 0.015) - (time.time() * 3))
                            color_offset = (wave + 1) * 3.5 
                            
                            color = get_smooth_color(color_offset)
                            pygame.draw.rect(screen, color, (px, py, BLOCK_SIZE, BLOCK_SIZE))
                
                current_x += 5 * (BLOCK_SIZE + BLOCK_GAP) + (BLOCK_SIZE + BLOCK_GAP) * 2
                
            pygame.display.flip()
            clock.tick(FPS)
            
    finally:
        # ВАЖНО: Обязательно разблокируем клавиатуру!
        keyboard.unhook_all()
        
    pygame.quit()

if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("\n!!! ПРОИЗОШЛА ОШИБКА !!!")
        traceback.print_exc()
        input("\nНажмите Enter, чтобы закрыть...")
    except KeyboardInterrupt:
        pass