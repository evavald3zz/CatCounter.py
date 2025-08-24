# Eva Valdez
# COP 1000
# 2507034 
# Collaborator: Tutor 

# PSEUDOCODE 
# Start by importing the random module 
# Create a function that sorts the cats ages for the main module 
# Sort the list of cat ages in descending order and return the list 
# In the main function, create a randomly generated list of 49 integers from 1-16
# Create a variable to store the list of integers from the sorted function 
# Make a for loop with the given range of (0,49,7)
# Display the integers to the user with the given parameters (7x7 grid)
# Calculate the total ages of the cats from the sorted ages variable using the sum function 
# Display the oldest and youngest cat ages from the sorted ages variable using the max and min functions 
# Calculate the average cat ages by taking the total number of cat ages divided by the length of the sorted cat ages 
# Count the number of kittens, prime cats, mature cats, senior cats, and super senior cats using the given parameters 
# Display the sum of all ages, oldest age, youngest age, average age, number of kittens, mature cats, senior cats, and super senior cats in separate lines to the user 
# Call the main function 

import random

def sortedCatAges (catAges):
    catAges.sort(reverse=True)
    return catAges

def main():
    catAgeList = [random.randint(1,16) for _ in range(49)]
    sortedAges = sortedCatAges(catAgeList) 

    for cats in range (0,49,7):
        print (" ".join(f"{age:>2}" for age in sortedAges[cats:cats+7]))

    totalAges = sum(sortedAges)

    oldestCat = max(sortedAges)

    youngestCatAge = min(sortedAges)

    averageCatAge = totalAges / len(sortedAges)

    kittenCount = sum(1 for age in catAgeList if age <= 2)
    primeCatAge = sum(1 for age in catAgeList if 3 <= age <= 6)
    matureCatAge = sum(1 for age in catAgeList if 7 <= age <= 10)
    seniorCatAge = sum(1 for age in catAgeList if 11 <= age <= 14)
    superSeniorCatAge = sum(1 for age in catAgeList if age >= 15)

    print(f"\nSum of all ages:                {totalAges}")
    print(f"Oldest age:                       {oldestCat}")
    print(f"Youngest age:                     {youngestCatAge}")
    print(f"Average age:                      {averageCatAge:.2f}")
    print(f"Number of kittens:                {kittenCount}")
    print(f"Number of prime aged cats:        {primeCatAge}")
    print(f"Number of mature aged cats:       {matureCatAge}")
    print(f"Number of senior aged cats:       {seniorCatAge}")
    print(f"Number of super senior aged cats: {superSeniorCatAge}")

if __name__ == "__main__":
    main()










