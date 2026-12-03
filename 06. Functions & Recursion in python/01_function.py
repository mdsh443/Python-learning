# Function definition
def calculate_sum(a, b):  #(a, b) = > parameters
    sum = a + b
    print(sum)
    return sum

sum_1 = calculate_sum(5, 10)    # Function call; arguments
sum_2 = calculate_sum(1, 11)
sum_3 = calculate_sum(2, 19)    

#
def print_hello():
    print("Hello")
    
print_hello()
print_hello()
output = print_hello()
print(output)

# create a function that calculates the avg of 3 numbers:
def calc_avg(a, b, c):
    sum = a + b + c
    avg = sum/3
    print(avg) 
    return avg

calc_avg(2, 4, 6)
calc_avg(99, 98, 97)
print(calc_avg)
    

#
def calc_prod(a, b=3):
    product = a * b
    print(product)
    return product

p = calc_prod(2)