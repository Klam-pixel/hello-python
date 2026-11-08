def hello_world(name:str):
    print("ola world"+ name)
    print('-- your name is'+ str(len(name)))
def add_foo(num:int,num1:int)-> int:
  return num+num1+foo
print('hello world')
hello_world('kyle')
hello_world('cell')
hello_world('2002')
bar:int =1000
foo:int=10

names: list[str] = ['Kyle', 'Kris', 'Paris',]

for person_name in names:
   hello_world(person_name)
   

while foo>0:
    bar: int= add_foo(1,2)

    add_foo(1,2,)
    foo=foo-1
    print('what is bar?'+ str(bar))
    print('what is foo?'+ str(foo))


string_num = "7.5"
print(float(string_num))

print(string_num)



float_1 = 0.25
float_2 = 40.0
product = float_1 * float_2
big_string = " The product was " + str(product)
print(big_string)



skill_completed = "Python Syntax"
exercises_completed = 13
points_per_exercise = 5
point_total = 100
#The amount of points for each exercise may change, because points don't exist yet
point_total += exercises_completed * points_per_exercise
print ("I got " + str(point_total) + "points !")