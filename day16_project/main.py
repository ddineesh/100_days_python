import another_module
from turtle import Turtle, Screen

print(another_module.another_variable)

robbert = Turtle()
print(robbert)
robbert.shape("turtle")
my_screen = Screen()
robbert.color('coral')
robbert.forward(100)
robbert.left(120)
robbert.forward(100)
robbert.left(120)
robbert.forward(100)
my_screen.exitonclick()
print(my_screen.canvheight)
print(my_screen.canvwidth)


