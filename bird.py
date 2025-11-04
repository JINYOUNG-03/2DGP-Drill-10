from pico2d import load_image, get_time

import game_world
import game_framework

# 새의 크기 1m/1m
PIXEL_PER_METER_X = (146.0 / 1.5)  #97.3 pixel 1.5m
PIXEL_PER_METER_Y = (118.0 / 1.5)  #78.6 pixel 1.5m

# 새의 이동 속도: 20.00 km/h = 5.5556 m/s
BIRD_RUN_SPEED_KMPH = 20.0 # Km / Hour
BIRD_RUN_SPEED_MPM = (BIRD_RUN_SPEED_KMPH * 1000.0 / 60.0)
BIRD_RUN_SPEED_MPS = (BIRD_RUN_SPEED_MPM / 60.0)
BIRD_RUN_SPEED_PPS_X = (BIRD_RUN_SPEED_MPS * PIXEL_PER_METER_X)

# 새의 날개짓 속도 : 30fps
BIRD_TIME_PER_ACTION = 0.2
BIRD_ACTION_PER_TIME = 1.0 / BIRD_TIME_PER_ACTION
BIRD_FRAMES_PER_ACTION_0 = 5    # 첫 번째 행동 (frameY == 0) 에서의 프레임 수
BIRD_FRAMES_PER_ACTION_1 = 6    # 나머지 행동에서의 프레임 수

class Bird:
    def __init__(self,x,y):
        self.x, self.y = x,y
        self.dir = 1
        self.frameX = 0
        self.frameY = 0
        self.image = load_image('bird_animation.png')




    def update(self):
        self. x += BIRD_RUN_SPEED_PPS_X * game_framework.frame_time * self.dir
        if(self.frameY == 0):
            self.frameX = (self.frameX + BIRD_FRAMES_PER_ACTION_0 + BIRD_ACTION_PER_TIME * game_framework.frame_time) % 5
            if(self.frameX > 4):
                self.frameY += 1
                self.frameX = 0
        elif(self.frameY > 0):
            self.frameX = (self.frameX + BIRD_FRAMES_PER_ACTION_1 + BIRD_ACTION_PER_TIME * game_framework.frame_time) % 6
            if(self.frameX > 5):
                self.frameY += 1
                self.frameX = 0
                if(self.frameY >= 3):
                    self.frameY = 0
                    self.frameX = 0

        if(self.x >= 1600 - (PIXEL_PER_METER_X / 4)):
            self.dir = -1
        elif(self.x <= (PIXEL_PER_METER_X / 4)):
            self.dir = 1



    def draw(self):
       if(self.dir==1):
              self.image.clip_composite_draw(int(self.frameX) * int(183), self.frameY * int(168), int(183), int(168), 0, '', self.x, self.y, PIXEL_PER_METER_X, PIXEL_PER_METER_Y)
       elif(self.dir==-1):
              self.image.clip_composite_draw(int(self.frameX) * int(183), self.frameY * int(168), int(183), int(168), 0, 'h', self.x, self.y, PIXEL_PER_METER_X, PIXEL_PER_METER_Y)


