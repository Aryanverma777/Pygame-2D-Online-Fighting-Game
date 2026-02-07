import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, width, height, frames, frame_s):
        super().__init__()
        self.width = width
        self.height = height
        self.x = 0
        self.y = 450
        self.frames = frames
        self.frame_s = frame_s
        self.attack = False
        self.i = 0
        self.direction = 'right'
        self.index = 0
        self.current_frame = frames[self.i][self.index]
        self.player_rect = pygame.Rect(0,0,self.width,self.height)

    def move(self,w_width,w_height):
        
        key = pygame.key.get_pressed()
        
        self.player_rect.bottomleft = [self.x,self.y]

        if key[pygame.K_a]:
            self.x -= 5
            self.i = 4
            self.attack = True
            self.direction = 'left'
        if key[pygame.K_d]:
            self.x +=5
            self.i = 4
            self.attack = True
            self.direction = 'right'
        if key[pygame.K_SPACE]:
            pass
        if key[pygame.K_k]:
            self.i = 1
            self.attack = True
        if key[pygame.K_o]:
            self.i = 2
            self.attack = True
        if key[pygame.K_p]:
            self.i = 3
            self.attack = True

        # check borders

        if (self.player_rect.left <= 0):
            self.player_rect.left = 1
        if(self.player_rect.right >= w_width):
            self.player_rect.right = w_width -1

    def draw(self, surface):
        surface.blit(self.current_frame, (self.player_rect.x, self.player_rect.y))

    def update_frame(self):
        dt = pygame.time.get_ticks() / 1000.0
        if dt % 0.1 < 0.02:
            self.index += 1
            if self.index >= len(self.frames[self.i]):
                if self.attack:
                    self.i = 0
                    self.index = 0
                    self.attack = False
                self.index = 0
            if self.direction == 'left':
                self.current_frame = pygame.transform.flip(self.frames[self.i][self.index], True, False)
            elif self.direction == 'right':
                self.current_frame = self.frames[self.i][self.index]
    def update_state(self,i):
        self.i = i




def frames(path):
    img = pygame.image.load(path).convert_alpha()
    frames = []
    img_width, img_height = img.get_size()
    for i in range(img_width // 128):
        frame = img.subsurface(pygame.Rect((i * 128, 0, 128, 128)))
        extended_frame = pygame.transform.scale(frame, (128*2,128*2))
        frames.append(extended_frame)
        
    
    return frames