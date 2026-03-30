from animal import Animal, Cat, Dog

my_cat = Cat("Fluffy")
my_dog = Dog("Rex")

neigbours_dog = Dog("Chilly")


my_dog.dog_sees(neigbours_dog)
my_dog.dog_sees(my_cat)

my_cat.sees(my_dog)