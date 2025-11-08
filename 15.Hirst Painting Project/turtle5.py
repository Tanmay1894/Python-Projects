import turtle as t
import colorgram as c
import random


tim = t.Turtle()
color = c.extract("C:/Users/patil/Downloads/images.jpg",30)
color_list=[]
for i in color:
	r = i.rgb.r
	g = i.rgb.g
	b = i.rgb.b
	color_list.append((r,g,b))

print(color_list)

