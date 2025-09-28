import pygame
import pytmx

# ==========================
# Config
# ==========================
TILE_SIZE = 16
MAP_W, MAP_H = 500 * 16, 20 * 16
ZOOM = 2  # scale màn hình lên
BASE_WIDTH, BASE_HEIGHT = 20 * 16, 20 * 16  # kích thước gốc (camera view)
SCREEN_WIDTH, SCREEN_HEIGHT = BASE_WIDTH * ZOOM, BASE_HEIGHT * ZOOM

# ==========================
# Camera
# ==========================
class Camera:
    def __init__(self, map_width, map_height):
        self.x, self.y = 0, 0
        self.map_width = map_width
        self.map_height = map_height

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        # giữ camera trong map
        self.x = max(0, min(self.x, self.map_width - BASE_WIDTH))
        self.y = max(0, min(self.y, self.map_height - BASE_HEIGHT))

# ==========================
# Load map từ Tiled
# ==========================
def load_map(filename):
    tmx_data = pytmx.load_pygame(filename)
    map_width = tmx_data.width * tmx_data.tilewidth
    map_height = tmx_data.height * tmx_data.tileheight
    map_surface = pygame.Surface((map_width, map_height), pygame.SRCALPHA)

    for layer in tmx_data.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, gid in layer:
                tile = tmx_data.get_tile_image_by_gid(gid)
                if tile:
                    map_surface.blit(tile, (x * tmx_data.tilewidth, y * tmx_data.tileheight))

    return map_surface, map_width, map_height

# ==========================
# Main
# ==========================
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # màn hình gốc (nhỏ)
    base_surface = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))

    # Load map
    map_surface, map_w, map_h = load_map("mymap.tmx")
    camera = Camera(map_w, map_h)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Input di chuyển camera
        keys = pygame.key.get_pressed()
        speed = 4
        if keys[pygame.K_a]:
            camera.move(-speed, 0)
        if keys[pygame.K_d]:
            camera.move(speed, 0)
        if keys[pygame.K_w]:
            camera.move(0, -speed)
        if keys[pygame.K_s]:
            camera.move(0, speed)

        # Vẽ vào base surface
        base_surface.fill((0, 0, 0))
        base_surface.blit(
            map_surface,
            (0, 0),
            area=pygame.Rect(camera.x, camera.y, BASE_WIDTH, BASE_HEIGHT)
        )

        # Scale lên màn hình chính
        scaled_surface = pygame.transform.scale(base_surface, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(scaled_surface, (0, 0))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
