# enter 3 movie and move into a list and print

movies =[]
movie1 = input("please enter the first movie ")
movie2 = input("please enter the 2nd movie ")
movie3 = input("please enter the 3rd  movie ")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)
print(movies)

# OR we can use just append the list and enter the data

movies.append(input("enter the 1st movie"))
movies.append(input("enter the 2nd movie"))
movies.append(input("enter the 3rd movie"))

print(movies)
