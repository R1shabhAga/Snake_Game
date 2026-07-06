from turtle import Turtle
START_POSITION = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE = 20

class Snake:
  def __init__(self):
    self.segment = []
    self.createSnake()
    self.head = self.segment[0]
    self.direction = 0

  def createSnake(self):
    for pos in START_POSITION:
      newSquare = Turtle("square")
      newSquare.color("white")
      newSquare.penup()
      newSquare.goto(pos)
      self.segment.append(newSquare)

  def move(self):
    for i in range(len(self.segment)-1,0,-1):
      newX = self.segment[i-1].xcor()
      newY = self.segment[i-1].ycor()
      self.segment[i].goto(newX,newY)
    self.segment[0].forward(MOVE_DISTANCE)
  
  def up(self):
    if self.direction != 270:
      self.head.setheading(90)
      self.direction = 90
  def down(self):
    if self.direction != 90:
      self.head.setheading(270)
      self.direction = 270
  def left(self):
    if self.direction != 0:
      self.head.setheading(180)
      self.direction = 180
  def right(self):
    if self.direction != 180:
      self.head.setheading(0)
      self.direction = 0
    
  def add(self):
    newSquare = Turtle("square")
    newSquare.color("white")
    newSquare.penup()
    newX, newY = self.segment[-1].pos()
    newSquare.goto(newX, newY)
    self.segment.append(newSquare)
  def reset(self):
    for i in self.segment:
      i.goto(1000,1000)
    self.segment.clear()
    self.createSnake()
    self.head = self.segment[0]
   