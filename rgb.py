import turtle as t
import time
txt=input("Enter a number: ")
size=input("Enter a size number: ")
if size.isdigit():
    print("valid size")
else:
    print("invalid size, program failed")
    while True:
        print("")
        time.sleep(100)
printer=(input("printer mode? (y/n)(recommended, else can cause crashes): "))
t.speed(0)
t.penup()
t.goto(-500, 300)
t.pendown()
screen = t.Screen()
screen.tracer(0, 0)
digit=0
t.width(int(size))
if printer=="y":
    for _ in range(len(txt)):
        if txt[digit]=="1" or txt[digit]=="4" or txt[digit]=="7":
            t.color("red")
        elif txt[digit]=="2" or txt[digit]=="5" or txt[digit]=="8":
            t.color("green")
        elif txt[digit]=="3" or txt[digit]=="6" or txt[digit]=="9":
            t.color("blue")
        elif txt[digit]=="0":
            t.color("white")
        else:
            t.color("black")
        t.forward(int(size))
        digit += 1
        if t.xcor() >= 500:
            t.penup()
            t.goto(-500, t.ycor() - int(size))
            t.pendown()
            screen.update()
elif printer=="n":
    screen.tracer(100000, 0)
    for _ in range(len(txt)):
        if txt[digit]=="1" or txt[digit]=="4" or txt[digit]=="7":
            t.color("red")
        elif txt[digit]=="2" or txt[digit]=="5" or txt[digit]=="8":
            t.color("green")
        elif txt[digit]=="3" or txt[digit]=="6" or txt[digit]=="9":
            t.color("blue")
        elif txt[digit]=="0":
            t.color("white")
        else:
            t.color("black")
        t.forward(int(size))
        digit += 1
        if t.xcor() >= 500:
            t.penup()
            t.goto(-500, t.ycor() - int(size))
            t.pendown()
    screen.update()
else:
    print("invalid printer, the program will do nothing")
t.done()