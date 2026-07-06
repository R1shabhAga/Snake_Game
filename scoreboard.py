from turtle import Turtle


class Scoreboard(Turtle):
  def __init__(self):
    super().__init__()
    self.currentScore = 0
    with open("data.txt") as data:
      self.highScore = int(data.read())
    self.color("white")
    self.penup()
    self.goto(0,265)
    self.hideturtle()
    self.showScore()
    
  
  def showScore(self):
    self.clear()
    self.write(f"Score: {self.currentScore} High Score {self.highScore}", align="center", font=("Arial", 20, "normal"))
  
  def reset(self):
    if self.currentScore > self.highScore: 
      self.highScore = self.currentScore
      with open("data.txt", mode="w") as data:
        data.write(f"{self.highScore}")
    self.currentScore = 0
    self.showScore()
  # def gameOver(self):
  #   self.goto(0,0)
  #   self.write(f"Game Over", align="center", font=("Arial", 20, "normal"))


  def updatescore(self):
    self.currentScore += 1
    self.clear()
    self.showScore()
    
    


