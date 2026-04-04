from turtle import Turtle,Screen
import random

screen = Screen()
screen.setup(width=800,height=600)
screen.title(titlestring="Shell Yeah! Racing")
screen.bgpic("resized_image.gif")




COLORS= ["turquoise","magenta","gold","navy","orange"]
no_of_players = screen.numinput(title="Number's of player's",prompt="Enter the number of player's",default=2,minval=2,maxval=5)

screen.tracer(0)

X_COORDINATE = 0
match int(no_of_players):
    
     case 2:
         y_coorindates = [-100,100]
         options = [COLORS[i] for i in range(2)]
     case 3:
          y_coorindates = [-200,0,200]
          options = [COLORS[i] for i in range(3)]
     case 4:
          y_coorindates = [-200,-100,100,200]
          options = [COLORS[i] for i in range(4)]
     case 5:
          y_coorindates = [-200,-100,0,100,200]
          options = [COLORS[i] for i in range(5)]
        
my_turtle = None
while my_turtle not in options:
    my_turtle = screen.textinput(
        title="Choose your turtle",
        prompt=f"Choose your color from: {options}"
    )
    if my_turtle:
        my_turtle = my_turtle.lower().strip()
    

bale = []


for player in range(int(no_of_players)):
    turtle = Turtle()
    turtle.penup()
    turtle.shape("turtle")
    turtle.color("black",COLORS[player])
    turtle.goto(-300,y_coorindates[player])
    bale.append(turtle)
 

screen.update()
screen.tracer(1)
not_at_finished_line = True
while not_at_finished_line :
   turtle = random.choice(bale)
   turtle.forward(random.randint(0,10))
   if turtle.xcor() >= 350:
       not_at_finished_line = False
       if turtle.fillcolor().lower() == my_turtle:
           print(f"You Win! {turtle.fillcolor()} is Winner .")
       else:
           print(f"You Loose! Winner is {turtle.fillcolor()} .")


screen.mainloop()