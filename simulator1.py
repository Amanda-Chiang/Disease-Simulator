import random
import math
from matplotlib import pyplot as plt
import numpy as np

def image_example():
    '''should produce red,purple,green squares
    on the diagonal, over a black background'''
    # RGB indexes
    red,green,blue = range(3)
    # img array 
    # all zeros = black pixels
    # shape: (150 rows, 150 cols, 3 colors)
    img = np.zeros((150,150,3))
    for x in range(50):
        for y in range(50):
            # red pixels
            img[x,y,red] = 1.0
            # purple pixels
            # set 3 color components 
            img[x+50, y+50,:] = (.5,.0,.5)
            # green pixels
            img[x+100,y+100,green] = 1.0
    plt.imshow(img)

def normpdf(x, mean, sd):
    """
    Return the value of the normal distribution 
    with the specified mean and standard deviation (sd) at
    position x.
    You do not have to understand how this function works exactly. 
    """
    var = float(sd)**2
    denom = (2*math.pi*var)**.5
    num = math.exp(-(float(x)-float(mean))**2/(2*var))
    return num/denom

def pdeath(x, mean, sd):
    start = x-0.5
    end = x+0.5
    step =0.01    
    integral = 0.0
    while start<=end:
        integral += step * (normpdf(start,mean,sd) + normpdf(start+step,mean,sd)) / 2
        start += step            
    return integral    
    
recovery_time = 4 # recovery time in time-steps
virality = 0.2    # probability that a neighbor cell is infected in 
                  # each time step                                                  

class Cell(object):

    def __init__(self,x, y, state = "S"):
        self.x = x
        self.y = y 
        self.state = state# can be "S" (susceptible), "R" (resistant = dead), or 
                         # "I" (infected)
        self.time = 0
        
    def infect(self): # Step 2.1
        self.state = "I"
        self.time = 0


    def process(self, adjacent_cells, mean=5, stdev=1):
        """
        Processes the cell based on its current state and the states of adjacent cells.
        Implements recovery and mortality logic.

        Parameters:
        - adjacent_cells (list of Cell): The neighboring cells.
        - recovery_time (int): The number of time steps after which the cell recovers.
        - virality (float): The probability of infecting a susceptible neighbor.
        - mean (float): The mean time step at which death occurs.
        - stdev (float): The standard deviation for the death probability distribution.
        """
        if self.state == "I":
            # First, check if the cell should recover
            if self.time >= recovery_time:
                self.state = "S"
                print(f"Cell ({self.x}, {self.y}) has recovered and is now susceptible.")
                  # Recovery complete; no further processing needed this time step

            # Next, determine if the cell dies
            death_probability = pdeath(self.time, mean, stdev)
            death_roll = random.random()
            if death_roll <= death_probability:
                self.state = "R"
                print(f"Cell ({self.x}, {self.y}) has died.")
                  # Cell has died; no further processing needed

            # If the cell is still infected, attempt to infect adjacent cells
            if self.time >= 1:
                for neighbor in adjacent_cells:
                    if neighbor.state == "S":  # Check if the neighbor is susceptible
                        if random.random() <= virality:
                            neighbor.infect()

        # Increment the infection time counter
        self.time += 1

        
        
class Map(object):
    
    def __init__(self):
        self.height = 150
        self.width = 150           
        self.cells = {}

    def add_cell(self, cell): # Step 1.1 
        self.cells[(cell.x, cell.y)] = cell
        
    def display(self, mirror=None):
        """Visualizes the map grid with cells' states."""
        # Create an empty RGB image array
        img = np.zeros((self.height, self.width, 3))
        
        # Map cell states to RGB values
        state_colors = {
            "S": (0.0, 1.0, 0.0),  # Green for susceptible
            "I": (1.0, 0.0, 0.0),  # Red for infected
            "R": (0.5, 0.5, 0.5)   # Gray for resistant
        }
        
        # Fill the image with the cells' states
        for (x, y), cell in self.cells.items():
            if cell.state in state_colors:
                img[x, y] = state_colors[cell.state]
        
        # Display the image
        plt.imshow(img)
        plt.axis('off')  # Turn off the axis
        plt.show()

        
    def adjacent_cells(self, x, y):
        """Returns a list of adjacent cells (north, south, east, west)."""
        list_of_adjacent_cells = []

        # Get neighboring cells safely using dict.get
        north = self.cells.get((x - 1, y))
        south = self.cells.get((x + 1, y))
        east = self.cells.get((x, y + 1))
        west = self.cells.get((x, y - 1))
        

        # Append non-None neighbors to the list
        if north:
            list_of_adjacent_cells.append(north)
        if south:
            list_of_adjacent_cells.append(south)
        if east:
            list_of_adjacent_cells.append(east)
        if west:
            list_of_adjacent_cells.append(west)
          
        return list_of_adjacent_cells
    
    def time_step(self):
        """Processes all cells for one time step and updates the display."""
        for cell in self.cells.values():  # Iterate over Cell objects
            cell.process(self.adjacent_cells(cell.x, cell.y))
        self.display()
    
        
            
def read_map(filename):
    """Reads cell coordinates from a file and creates a Map instance."""
    m = Map()
    with open(filename, 'r') as f:
        for line in f:
            x_str, y_str = line.strip().split(',')
            x = int(x_str)
            y = int(y_str)
            cell = Cell(x, y)
            m.add_cell(cell)
    return m

m2 = read_map("nyc_map.csv")
m2.cells[(39,82)].infect()
m2.add_cell(Cell(145,5))
m2.cells[(145,5)].infect()

for i in range(50):
    m2.time_step()


def main():
    
if __name__ == "__ main__":
    main()

