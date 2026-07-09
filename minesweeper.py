import random
import time
import pygame


displaylengthx = 1920
displaylengthy= 1080

difficulty = []
grid = []
temprow = []
futuregrid = []

Easy = [9,9,10]
Medium = [16,16,40]
Hard = [16,30,99]
difficulty.append(Easy)
difficulty.append(Medium)
difficulty.append(Hard)

#create screen

difficultychoose = int(input("1 = East\n2 = Medium\n3 = Hard\nInput a number 1-3 to select difficulty: ")) - 1

screenlengthx = difficulty[difficultychoose][0]
screenlengthy = difficulty[difficultychoose][1]

print(difficulty[difficultychoose], screenlengthx, screenlengthy)

for columns in range(screenlengthx):
    for row in range(screenlengthy):
        temprow.append(0)
    
    grid.append(temprow.copy())
    temprow.clear()

futuregrid = [row.copy() for row in grid]
#print screen
    
def printgrid():
    print("New: ")
    for i in range(len(grid)):
        print(futuregrid[i])
        i += 1

printgrid()

#input coords

#checkx = int(input("X coord:"))
#checky = int(input("Y coord:"))

#check how many cells are alive around input cell



def setcell(x, y, status, futuregrid):
    futuregrid[y].pop(x)
    futuregrid[y].insert(x, status)


#print("Coordinate location: " + str(checkx) + ", " + str(checky))
#print("Cells alive around it: " + str(checkcell(checkx, checky)))



def rendercells():
    cellwidth = int(displaylengthx / len(grid[0]))
    cellheight = int(displaylengthy / len(grid))
    cellcolor = pygame.Color(255,255,255)
    for row in range(len(grid)):
        celly = row * cellheight
        for columns in range(len(grid[0])):
            cellx = columns * cellwidth
            cell = pygame.Rect(cellx, celly, cellwidth, cellheight)
            if grid[row][columns] == 1:
                cellcolor = pygame.Color(255, 255, 255)
            else:
                cellcolor = pygame.Color(0, 0, 0)
            #pygame.draw.rect(display, cellcolor, cell)


def findclick(x, y):
    

#pygame.init()
#display = pygame.display.set_mode((displaylengthx, displaylengthy))
#pygame.display.init()
#clock = pygame.time.Clock()
#running = True

#while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    #for event in pygame.event.get():
        #if event.type == pygame.QUIT:
            running = False

   #printgrid()

    #pygame.Surface.fill(display, pygame.Color(0, 0, 0))


    #time.sleep(1)
    
   # pygame.display.flip()

    #clock.tick(60)  # limits FPS to 60
#pygame.quit()