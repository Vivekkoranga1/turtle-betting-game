from turtle import Turtle,Screen
import random




screen = Screen()
screen.setup(width=800,height=600)
screen.title(titlestring="Catch Me If You Can...")


COLORS= ["turquoise","magenta","gold","navy","orange"]


no_of_players = screen.numinput(title="Number's of player's",prompt="Enter the number of player's",default=2,minval=2,maxval=5)



X_COORDINATE = 0
match no_of_players:
    
     case 2:
         y_coorindates = [-100,100]
     case 3:
          y_coorindates = [-200,0,200]
     case 4:
          y_coorindates = [-200,-100,100,100]
     case 5:
          y_coorindates = [-200,-100,0,100,200]
         
        
         

bale = []


for player in range(int(no_of_players)):
    turtle = Turtle()
    turtle.penup()
    turtle.shape("turtle")
    turtle.color("black",COLORS[player])
    turtle.goto(-300,y_coorindates[player])
    bale.append(turtle)
 


not_at_finished_line = True
while not_at_finished_line :
   turtle = random.choice(bale)
   turtle.forward(random.randint(0,10))
   if turtle.xcor() >= 350:
       not_at_finished_line = False
   










screen.mainloop()