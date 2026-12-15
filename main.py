# Online Python compiler (interpreter)
# Write and run Python online using this editor.
import random
import math
import time

def info_string_creation():
  n = int(input('How many names do you want to add?: '))
  name_string = ""
  for i in range(n):
    if i != n-1:
      name_string+=input('Please type in a name: ') + ";"
      name_string+=input('Please type in an age: ') + ","
      print(name_string)
    else:
      name_string+=input('Please type in a name: ') + ";"
      name_string+=input('Please type in an age: ')
      print(name_string)
  
  return name_string

name_string = info_string_creation()
names = name_string.split(",")

def dictionary_creation():
  person = {}
  for i in range(len(names)):
    individual = names[i].split(";")
    person[individual[0]] = individual[1]
  print(person)

dictionary_creation()
  
  

print("Also try Visualize to understand code.")