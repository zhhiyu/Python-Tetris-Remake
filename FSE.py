# FSE
# Zhiyu Su
# Tetris

from pygame import *
from random import *
from pprint import *

screen = display.set_mode((1000, 1000))

width = 11
height = 25
blocksize = 40
center = (1000 - width * blocksize) // 2

##init()
##screen = display.set_mode((800,600))
##fireSound = mixer.Sound("laser.wav")
##mixer.music.load("latin music.mp3")
##mixer.music.play()


BROWN = (93,59,33)

block = [] #add blocks
block.append("filler")  #this is at 0
block.append(image.load("Tetrominoes/Tetromino_block1_5.png")) #blue/teal block Line
block.append(image.load("Tetrominoes/Tetromino_block1_4.png")) #purple block T shape
block.append(image.load("Tetrominoes/Tetromino_block1_8.png")) #yellow block Square
block.append(image.load("Tetrominoes/Tetromino_block1_6.png")) #green block S shape
block.append(image.load("Tetrominoes/Tetromino_block1_7.png")) #red block Z shape
block.append(image.load("Tetrominoes/Tetromino_block1_9.png")) #orange block L shape
block.append(image.load("Tetrominoes/Tetromino_block1_2.png")) #dark blue block backwards L shape

#tet[piece][rot][x][y]
tet = [
    #line
    [[[1, 1, 1, 1]], #horizontal
        [[1], [1], [1], [1]], #vertical
        [[1, 1, 1, 1]],
        [[1], [1], [1], [1]]],

    #T shape
    [[[0, 2, 0], [2, 2, 2]],
        [[2,0], [2,2], [2,0]],
        [[2, 2, 2], [0, 2, 0]],
        [[0,2], [2,2], [0,2]]],

    #square
    [[[3, 3], [3, 3]],
        [[3, 3], [3, 3]],
        [[3, 3], [3, 3]],
        [[3, 3], [3, 3]]],

    #S shape
    [[[0, 4, 4], [4, 4, 0]],
        [[4, 0], [4, 4],[0, 4]],
        [[0, 4, 4], [4, 4, 0]],
        [[4, 0], [4, 4],[0, 4]]],
    
    #Z shape
    [[[5, 5, 0], [0, 5, 5]],
        [[0, 5], [5, 5], [5, 0]],
        [[5, 5, 0], [0, 5, 5]],
        [[0, 5], [5, 5], [5, 0]]],

    #L shape (orange)
    [[[0, 0, 6], [6, 6, 6]],
        [[6, 0], [6, 0], [6, 6]],
        [[6, 6, 6], [6, 0, 0]],
        [[6, 6], [0, 6], [0, 6]]],

   #backwards L shape (blue)
    [[[7, 0, 0], [7, 7, 7]],
        [[7, 7], [7, 0], [7, 0]],
        [[7, 7, 7], [0, 0, 7]],
        [[0, 7], [0, 7], [7, 7]]]]

font.init()
text = font.SysFont("Bodoni", 50)

def grid():
    return [[0] * width for i in range(height)]

def drawgrid(grid,x,y):
    for y in range(height-5):
        for x in range(width-1):
            draw.rect(screen, BROWN, (center + x * blocksize +21, center + y * blocksize - 135, blocksize, blocksize), 1)

def drawpiece(x, y, tet, rot): #puts the currentblock on the grid
    for i in range(len(tet[rot])):
        for j in range(len(tet[rot][i])):
            if tet[rot][i][j] > 0:
                drawblock(x + j, y + i, tet[rot][i][j])

def drawblock(x, y, c):
    pic = block[c]
    px = (center + x * blocksize) - blocksize * 2 + 11
    py = (center + y * blocksize) - blocksize * 6 - 145
    screen.blit(pic, (px, py))

def drawside(x,y,tet,rot): #puts the blocks on the side boxes
    for i in range(len(tet[rot])):
        for j in range(len(tet[rot][i])):
            if tet[rot][i][j] > 0:
                drawbox(x, y, tet[rot][i][j], i, j)
                
def drawbox(x,y,c, i, j):
    pic = block[c]
    px = x + j * blocksize
    py = y + i * blocksize
    screen.blit(pic, (px, py))


def collide(x, y, tet, rot, grid):
    for i in range(len(tet[rot])):
        for j in range(len(tet[rot][i])):
            if tet[rot][i][j] > 0:
                if x + j == 0 or x + j >= width or y + i >= height or grid[y + i][x + j] > 0: #if a part of the block hits either walls, reaches the bottom, or comes in contact with another block 
                    return True  #collides
    return False

def add(x, y, tet, rot, grid):
    for i in range(len(tet[rot])):
        for j in range(len(tet[rot][i])):
            if tet[rot][i][j] > 0:
                grid[y+i][x+j] = tet[rot][i][j]
                
def clearline(grid):
    cleared = 0
    newgrid = []

    for y in range(5, 25):
        full = True
        for x in range(1, 11):
            if grid[y][x] == 0:
                full = False
        if full:
            cleared += 1
        else:
            newgrid.append(grid[y])

    empty = [[0] * width for i in range(cleared)]
    newgrid = empty + newgrid
    grid[5:25] = newgrid
    return cleared
                        
def reset():
    global x, y, frame, board, randomtet, rot, heldcount, held, score, level, speed, linesCleared
    x = 5
    y = 5
    frame = 0
    board = grid()
    randomtet = []
    for i in range(4):
        randomtet.append(randint(0,len(tet)-1))
    rot = 0
    heldcount = 0
    held = -1 #-1 means there is no held block yet
    score = 0
    level = 1
    speed = 10
    linesCleared = 0

hs = [0,0,0,0]

page = "menu"

running = True
while running:
    rotate = False
    holding = False
    hard = False #hard drop
    for evt in event.get():
        if evt.type == KEYDOWN:
            if evt.key == K_UP and page == "game":
                rotate = True #does not rotate more when you hold the key
            if evt.key == K_c and page == "game":
                holding = True
            if evt.key == K_SPACE and page == "game":
                hard = True
        if evt.type == QUIT:
            running = False
            
    mx, my = mouse.get_pos()
    mb = mouse.get_pressed()            
    keys = key.get_pressed()
    
    pages = ["game","instructions","pause","over"]
    
    if page == "menu":
        menu = image.load("FSE images/MENU.png")
        screen.blit(menu,(0,0))
        buttons = [Rect(293,y*130+300,426,93) for y in range(2)]
        for i in range(len(buttons)):
            draw.rect(screen,(255,255,0),buttons[i],-1) #buttons when pressed
            if buttons[i].collidepoint(mx,my):
                if mb[0]==1:
                    page = pages[i] #changes the tool
                    reset()
        for i in range(4):
            txtPic=text.render(f"{hs[i]}", True, BROWN)
            screen.blit(txtPic,(450,i*85+605))
        
    elif page == "game":
        gamescreen = image.load("FSE images/GAME.png")
        screen.blit(gamescreen,(0,0))

        drawgrid(grid,210,200)
        drawpiece(x, y, tet[randomtet[0]], rot)

        #hold,current,score,next

        if held != -1:
            drawside(40, 160,tet[held],0)
            
        drawside(745,195,tet[randomtet[0]],0)

        txtPic=text.render(f"{score}", True, BROWN)
        screen.blit(txtPic,(80,555))
        txtPic=text.render(f"{linesCleared}", True, BROWN)
        screen.blit(txtPic,(120,800))
        txtPic=text.render(f"{level}", True, BROWN)
        screen.blit(txtPic,(510,63))

        drawside(750,525,tet[randomtet[1]],0)
        drawside(750,625,tet[randomtet[2]],0)
        drawside(750,725,tet[randomtet[3]],0)

        #moving
        if keys[K_RIGHT] and collide(x+1, y, tet[randomtet[0]], rot, board) == False:
                x += 1
        elif keys[K_LEFT] and collide(x-1, y, tet[randomtet[0]], rot, board) == False:
                x -= 1
        elif keys[K_DOWN] and collide(x, y+1, tet[randomtet[0]], rot,board) == False:
                y += 1
                score += 10
        if rotate:
            if collide(x, y, tet[randomtet[0]], (rot + 1) % 4, board) == False:
                rot = (rot + 1) % 4
        if hard:   
            if keys[K_SPACE] and collide(x, y+1, tet[randomtet[0]],rot,board) == False: #HARD DROP
                while collide(x, y+1, tet[randomtet[0]],rot,board) == False:
                    y += 1
                score += 500

        if holding: #HOLDING
            if keys[K_c] and heldcount == 0:
                heldcount = 1 #only can hold once per drop
                if held == -1: #first time when game loads, there is no held block
                    x = 5
                    y = 5
                    rot = 0
                    held = randomtet[0]
                    del randomtet[0]
                    randomtet.append(randint(0,len(tet)-1))
                else:
                    x = 5
                    y = 5
                    rot = 0
                    prev = randomtet[0] #swaps the held block with the current one
                    randomtet[0] = held
                    held = prev
        
        frame += 1
        if frame % speed == 0:  #smaller number faster it goes
            if collide(x, y + 1, tet[randomtet[0]], rot, board) == False:
                y += 1  #falls
            else:
                add(x, y, tet[randomtet[0]], rot, board)
                clear = clearline(board)
                if clear > 0:
                    score += clear * 1000
                    linesCleared += clear
                    if linesCleared >= level *10:
                        level +=1
                        if speed > 1: #1 is the fastest it can go
                            speed -= 1
                
                del randomtet[0]
                x = 5
                y = 5
                rot = 0
                randomtet.append(randint(0, len(tet) - 1))
                heldcount = 0
                for i in range(len(tet[randomtet[0]][rot])): #if a block spawns and there's already one there, gameover
                    for j in range(len(tet[randomtet[0]][rot][i])):
                        if tet[randomtet[0]][rot][i][j] > 0 and board[y+i][x+ j] > 0:
                            page = "gameover"

        for gy in range(height): #draws blocks that have stopped
            for gx in range(width):
                if board[gy][gx] > 0:
                    drawblock(gx, gy, board[gy][gx])

        if keys[K_ESCAPE]:
            page = "pause" #changes the page
                
    elif page == "instructions":
        instructions = image.load("FSE images/INSTRUCTIONS.png")
        screen.blit(instructions,(0,0))
        back = Rect(287,765,426,93)
        draw.rect(screen,(255,255,0),back,-1)
        if back.collidepoint(mx,my):
            if mb[0]==1:
                page = "menu" #changes the page

    elif page == "pause":
        pause = image.load("FSE images/PAUSE.png")
        screen.blit(pause,(0,0))
        buttons = [Rect(287,y*130+593,426,93) for y in range(2)]
        resume = Rect(374,275,272,256) #the word "Resume" and the round button under it
        for i in range(len(buttons)):
            draw.rect(screen,(255,255,0),buttons[i],-1)
            if mb[0]==1 and buttons[0].collidepoint(mx,my):
                    page = "menu"
            if mb[0]==1 and buttons[1].collidepoint(mx,my):
                page = "game"
                reset()
        if mb[0]==1 and resume.collidepoint(mx,my):
            page = "game" #goes back without resetting
        
    elif page == "gameover":
        gameover = image.load("FSE images/GAME OVER.png")
        screen.blit(gameover,(0,0))
        txtPic=text.render(f"{score}", True, BROWN)
        screen.blit(txtPic,(460,375))
        for i in range(4):
            if score > hs[i] and score not in hs: #only adds the score once
                hs[i+1:] = hs[i:-1]
                hs[i] = score
                break

        buttons = [Rect(287,y*130+593,426,93) for y in range(2)]
        for i in range(len(buttons)):
            draw.rect(screen,(255,255,0),buttons[i],-1)
            if mb[0]==1 and buttons[0].collidepoint(mx,my):
                page = "menu"
            if mb[0]==1 and buttons[1].collidepoint(mx,my):
                page = "game"
                reset()
        
    time.wait(50)
    display.flip()

quit()
