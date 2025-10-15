#Week1_R_Activities

#write a for loop that iterates through 1-10 and prints number
for (number in 1:10){
  print(number)
}

#for loop 10-30 printing numbers divisible by 5
for (number in 10:30){
  if (number %% 5 == 0) {
    print(number)
  }
}

#while loop counts 1:10, stops after 10 prints results
q2number <- 1 #initialize counter variable
while (q2number <= 10) { #condition
  print(q2number)
  q2number <- q2number + 1 #increment the counter
}

#while loop random 0:1, exit when >0.7
q3number <- 0
while (q3number <= 0.7) {
  q3number <- runif(1, min = 0, max = 1) #random number between 0 and 1
  print(paste("generated value:", q3number))
}#print the generated number


#create a list of squares of numbers from 1 to 10
squares <- c() #initialize empty vector
for (number in 1:10) {
  squares <- c(squares, number^2) #append square of number to vector
}
print(paste('the squares of numbers from 1 to 10 are:', paste(squares, collapse = ', ')))



#transpose a 2D array
#Given [[1,A], [2,B], [3,C]] return [[1,2,3], [A,B,C]]
transpose <- function(matrix) { 
  t_matrix <- matrix(NA, ncol = nrow(matrix), nrow = ncol(matrix)) #swapped dimensions
  for (i in 1:nrow(matrix)) {
    for (j in 1:ncol(matrix)) {
      t_matrix[j, i] <- matrix[i, j] #assign value to transposed position
    }
  }
  return(t_matrix)
}


#convert. Turn a list [1, 2, 2, 3, 4, 4, 5] into {1, 2, 3, 4, 5} using a set
originial_list <- c(1, 2, 2, 3, 4, 4, 5)
unique_set <- unique(originial_list) #get unique elements
print(unique_set)


#check membership of a set
#Given a set {1, 2, 3}, check if 2 and 5 are in it

my_set <- c(1, 2, 3)
check_values <- c(2, 5) #values to check
check_values %in% my_set


#last question, print the unique pairs from a list
# Define the list (vector in R)
my_list <- c(1, 2, 3)

# Generate all unique unordered pairs
pairs <- combn(my_list, 2, simplify = FALSE)

# Display the result
print(pairs)

