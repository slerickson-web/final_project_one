'''
Robin Personality Quiz
Created By Sonja Erickson
Project Summary: A 20 question personality Quiz that aim to
tell the user which of Batman's (6) Robins they are most similar to.
Date Created: 11/18/25
Last Update: 11/25/25
'''
#images needed
    #one group photo
    #6 individual photos
#text files needed
    #intro text
    #maybe save questions to a seperate file?
    #6 individual result texts
#Mod. 1 - Set up intro window
import graphics
WIDTH, HEIGHT = 1100, 600

def setup_window():
    #set dimensions
    win = graphics.GraphWin("Robin Quiz", WIDTH, HEIGHT)
    #set background color
    win.setBackground(graphics.color_rgb(0, 0, 0))
    
#def intro_screen:
    #Group photo on left half of window
    #groupimage = graphics.Image(graphics.Point(WIDTH/4,HEIGHT/2), "png name")
    #Intro text on Right half
    #box1 = graphics.Rectangle(graphics.Point(WIDTH*0.6, HEIGHT*0.2), graphics.Point(WIDTH*0.9, HEIGHT*0.8))
    #box1.setFill("white")
    #make whole window a button so they can "click anywhere to start"
#Mod. 2 - Part 1 (10 questions with 3 possible answers each coresponding to
#values a, b, and c. Meant to assign user to one pair of robins)
    #window has text across top half and three answer buttons across bottom
    #set up some sort of loop for each question
        #update question and answer text
        #each botton updates the value for a, b, or c
    #return a, b, and c
#Mod. 3 - compare values
    #compares values of a, b, and c to see which is highest
#Mod. 4 - tie breaker
    #run extra tie-breaker question dependant on which values are equal
#Mod. 5 - Part 2 (rus a set one of 3 sets of questions depending on result of
#part 1. Meant to find the final result. 10 questions four possible answers,
#two possible answers for each robin in duo decided by part 1)
    #same set-up for part 1 but the buttons have slightly different values
#run Mod. 3 and 4 again
#Mod. 6 - Final Window
    #display image and summary according to result of part 2
    