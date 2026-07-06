from turtle import Screen, Turtle
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
score = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

gameOn = True
while gameOn:
  screen.update()
  time.sleep(0.1)
  snake.move()
  
  if snake.head.distance(food) < 15:
    food.refresh()
    snake.add()
    score.updatescore()
  Xpos, Ypos = snake.head.pos()
  if Xpos < -280 or Xpos > 280 or Ypos < -280 or Ypos > 280:
    score.reset()
    snake.reset()
  

  for i in snake.segment[1:]:
   
    if snake.head.distance(i) < 10:
      score.reset()
      snake.reset()

  

screen.exitonclick()