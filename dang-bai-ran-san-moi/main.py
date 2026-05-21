import pygame

pygame.init()

# tao cua so
screen = pygame.display.set_mode((500,500))
# set cap
pygame.display.set_caption('Snake game')

running = True
while running:

    screen.fill((255, 255, 255))
    # surface: màn hình hoặc surface bạn vẽ lên
    # color: màu (RGB) ví dụ (255, 0, 0) là đỏ
    # start_pos: điểm bắt đầu (x1, y1)
    # end_pos: điểm kết thúc (x2, y2)
    # width: độ dày của line
    pygame.draw.line(screen, 
                     (255, 0, 0), (50, 50), 
                     (400, 400), 5)

    # pygame.draw.rect(surface, color, rect, width)
    # surface: màn hình vẽ
    # color: màu RGB (255, 0, 0)
    # rect: hình chữ nhật (x, y, width, height)
    # width:
    # 0 → tô kín (ô vuông đặc)
    # >0 → chỉ viền

    for evt in pygame.event.get():
        if evt.type == pygame.QUIT:
            running = False
    pygame.display.flip()
