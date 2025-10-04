import pygame
from pygame.locals import *
from chess_moves import*
import sys
import os
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS 
    except Exception:
        base_path = os.path.abspath(".")  
    return os.path.join(base_path, relative_path)
board=[['BR','BN','BB','BK','BQ','BB','BN','BR'],
       ['BP']*8,
       ['']*8,
       ['']*8,
       ['']*8,
       ['']*8,
       ['WP']*8,
       ['WR','WN','WB','WK','WQ','WB','WN','WR']]
c1=(153, 77, 0) 
c2=(255, 191, 128)
hc1=(180, 95, 0)
hc2=(255, 210, 160)
turn='W'
is_check={
    'W':False,
    'B':False
}
time_both={
    'W':600*1000,
    'B':600*1000
}

class piece:
    def __init__(self,text,x,y,size,c1,c2,hc1,hc2):
        self.text=text
        self.color=c1 if (x+y)%2==0 else c2
        self.hcolor=hc1 if (x+y)%2==0 else hc2
        self.rect=pygame.Rect(y*size,x*size,size,size)
        self.team='' if text=='' else text[0]
        self.piece='' if text=='' else text[1]
        self.tcol=(255,255,255) if text!='' and self.team=='W' else (0,0,0)
    def get_rect(self):
        return self.rect
    def click(self,event):
        return event.type==MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

def swap(p1,p2):
    p1.text,p2.text=p2.text,p1.text
    p1.team,p2.team=p2.team,p1.team
    p1.piece,p2.piece=p2.piece,p1.piece
    p1.tcol,p2.tcol=p2.tcol,p1.tcol
def promote(piece,team,r):
    if team=='W' and r==0:
        piece.text='WQ'
        piece.piece='Q'
    elif team=='B' and r==7:
        piece.text='BQ'
        piece.piece='Q'

def move(r,c,team,piece):
    global turn
    global is_check
    running=True
    moves=[]
    attack_move=[]
    if piece=='P':
        P(board,r,c,team,moves,attack_move)
    elif piece=='R':
        R(board,r,c,team,moves,attack_move)
    elif piece=='B':
        B(board,r,c,team,moves,attack_move)
    elif piece=='Q':
        Q(board,r,c,team,moves,attack_move)
    elif piece=='K':
        K(board,r,c,team,moves,attack_move)
    elif piece=='N':
        N(board,r,c,team,moves,attack_move)
    draw(board,moves,attack_move)
    time_draw()
    while running:
        time_draw()
        clock.tick(60)
        for e in pygame.event.get():
            if e.type==QUIT:
                pygame.quit()
                sys.exit()
            if e.type==MOUSEBUTTONDOWN:
                pos=pygame.mouse.get_pos()
                posi=[pos[1]//s_size,pos[0]//s_size]
                if [r,c]==posi:
                    running=False
                    break
                elif posi in moves:
                    hit.play()
                    if piece=='P':
                        promote(board[r][c],team,posi[0])
                    swap(board[r][c],board[posi[0]][posi[1]])
                    running=False
                    turn='B' if team=='W' else 'W'
                    is_check=ischeck(board,team,is_check,checks)
                    draw(board)
                    break
                elif posi in attack_move:
                    hit.play()
                    if piece=='P':
                        promote(board[r][c],team,posi[0])
                    piec=board[posi[0]][posi[1]]
                    if piec.piece=='K':
                        pygame.mixer.music.stop()
                        win.play()
                        screen.fill((0,0,0))
                        winner="White" if team=='W' else "Black"
                        game_over=font.render(winner+" WON",True,(255,255,255))
                        screen.blit(game_over,((size+((7*size)/9))//2-160,size//2))
                        pygame.display.flip()
                        pygame.time.delay(8000)
                        pygame.quit()
                        sys.exit()
                    piec.team=''
                    piec.text=''
                    piec.piece=''
                    swap(board[r][c],board[posi[0]][posi[1]])
                    running=False
                    turn='B' if team=='W' else 'W'
                    is_check=ischeck(board,team,is_check,checks)
                    draw(board)
                    break


def draw(board,moves=[],attack=[]):
    for r in range(8):
        for c in range(8):
            pos=pygame.mouse.get_pos()
            rect=board[r][c].get_rect()
            if(([rect.y//s_size,rect.x//s_size] in attack) or (board[r][c].piece=='K' and is_check[board[r][c].team]==True)):
                color=(255,0,0)
            else:
                if(rect.collidepoint(pos) or [rect.y//s_size,rect.x//s_size] in moves):
                    color=board[r][c].hcolor
                else:
                    color=board[r][c].color
            pygame.draw.rect(screen,color,rect)
            if board[r][c].text != '':
                piece_code = board[r][c].text 
                img = piece_images.get(piece_code)
                if img:
                    screen.blit(img, rect)
    pygame.display.flip()
def time_draw():
    global last_time
    current_time = pygame.time.get_ticks()
    delta = current_time - last_time
    time_both[turn] -= delta
    time_both[turn] = max(0, time_both[turn])
    last_time= current_time

    col=(255,210,180) if turn=='W' else (120,60,0)
    tcol=(255,210,180) if turn=='B' else (120,60,0)
    pygame.draw.rect(screen,col,(size,0,(size*7)/9,size))
    def center(text,i,back=0):
        text_size=text.get_width()
        right_size=(size*7)/9
        x=size+(right_size-text_size)//2
        y=(i*(size//3)-(size//3)//2)-back*36
        screen.blit(text,(x,y))

    st=str(time_both['B']//60000)+':'+str((time_both['B']//1000)%60)+':'+str(time_both['B']%100)
    text=font.render("Time Left Black",True,tcol)
    time=font.render(st,True,tcol)
    center(text,1,1)
    center(time,1)

    turned=font.render("White" if turn=='W' else "black",True,tcol)
    whose=font.render("Turn",True,tcol)
    center(whose,2,1)
    center(turned,2)

    st=str(time_both['W']//60000)+':'+str((time_both['W']//1000)%60)+':'+str(time_both['W']%100)
    text=font.render("Time Left White",True,tcol)
    time=font.render(st,True,tcol)
    center(text,3,1)
    center(time,3)
    pygame.display.flip()


pygame.init()
pygame.mixer.init()
info=pygame.display.Info()
screen_width,screen_height=info.current_w,info.current_h
screen=pygame.display.set_mode((screen_width,screen_height),pygame.NOFRAME)
size = screen_height
size = int(size // 8) * 8
s_size = size // 8
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
pygame.mixer.music.load(resource_path("music/main.mp3"))
pygame.mixer.music.play(-1)
hit = pygame.mixer.Sound(resource_path("music/wood.wav"))
win = pygame.mixer.Sound(resource_path("music/win.wav"))
checks = pygame.mixer.Sound(resource_path("music/check.flac"))
last_time=pygame.time.get_ticks()
piece_images = {}
pieces = ['WK', 'WQ', 'WR', 'WB', 'WN', 'WP', 'BK', 'BQ', 'BR', 'BB', 'BN', 'BP']
for row in range(8):
    for col in range(8):
        board[row][col]=piece(board[row][col],row,col,s_size,c1,c2,hc1,hc2)
for p in pieces:
    img = pygame.image.load(resource_path(f'chess_img/{p}.png')).convert_alpha()
    piece_images[p] = pygame.transform.smoothscale(img, (s_size, s_size))
draw(board)
while True:
    time_draw()
    draw(board)
    for e in pygame.event.get():
        if e.type==QUIT or (e.type==pygame.KEYDOWN and e.key==K_ESCAPE):
            pygame.quit()
            sys.exit()
        for r in range(8):
            for c in range(8):
                pic=board[r][c]
                if pic.click(e) and pic.text!='' and pic.team==turn:
                    move(r,c,pic.team,pic.piece)
