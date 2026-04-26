heads = int(input('How many people are attending the cookout? '))
numDogs = int(input('How many hotdogs should each person get? '))
dogPack = 10
bunPack = 8
totalBunDogs = heads * numDogs
#using (packsize -1) to compensate for the remainders
dogPackCount = (totalBunDogs + dogPack -1) //dogPack
bunPackCount = (totalBunDogs + bunPack -1) //bunPack
dogLeft = dogPackCount * dogPack - totalBunDogs
bunLeft = bunPackCount * bunPack - totalBunDogs

print(f"The minimum number of packages of hot dogs required {dogPackCount}")
print(f"The minimum number of packages of hot dog buns required {bunPackCount}")
print(f"The number of hot dogs that will be left over {dogLeft}")
print(f"The number of hot dog buns that will be left over {bunLeft}")
