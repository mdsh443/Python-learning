#Q.1: WAP to print the length of a list.

num = [43, 454, 11, 34,]
heroes = ("thor", "ironman", "superman", "batman", "spiderman")
country_cities = {
    "Bangladesh" : "Dhaka",
    "Sweden" : "Stockholm",
    "Italy" : "Venice",
    "Thailand" : "Bangkok",
}
 
def print_len(items):
    print(len(items))

print_len(num)
print_len(heroes)
print_len(country_cities)
print(type(print_len))

# Q.2: WAF to print the elements of list in a single line

name = ["thor", "ironman", "superman", "batman", "spiderman"]
name1 = input("enter name: ")
name.append(name1)

print(name)

def hero_name(items):
    for hero in items:
        print(hero, end=" ")
         
hero_name(name)
print()

# WAF to find the factorial of n. (n is the parameter)

