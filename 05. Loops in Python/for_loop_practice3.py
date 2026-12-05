# Write a program using a for loop to calculate and print:
# 1. How many latencies are greater than 100.
# 2. The sum of those matching latencies.
# Print both results after the loop finishes.

latencies = [30, 120, 80, 200, 150, 50]
count = 0
total = 0

for latency in latencies:
    if latency > 100:
        count += 1
        total += latency

print(count)
print(total)


# Write a program using a for loop to count:
# 1. How many latencies are greater than 100.
# 2. How many latencies are less than or equal to 100.
# Print both counts after the loop finishes.

latencies = [25, 100, 160, 80, 210, 45]
count = 0
count1 = 0

for latency in latencies:
    if latency > 100:
        count += 1
    
    if latency <= 100:
        count1 += 1

print(count)
print(count1)

# Write a program using a for loop to calculate:
# 1. How many values are greater than 5.
# 2. How many values are less than or equal to 5.
# 3. The sum of the values greater than 5.

packet_losses = [0, 2, 7, 5, 12, 1, 9]
count = 0
count1 = 0
total_loss = 0

for loss in packet_losses:
    if loss > 5:
        count += 1
        total_loss += loss
        
    if loss <= 5:
        count1 += 1
               
print(count)
print(total_loss)
print(count1) 


# Write a program using a for loop to count readings in these three categories:
# 1. Low: less than 50.
# 2. Moderate: from 50 to 100, including both.
# 3. High: greater than 100.
# Print each category’s count with a clear label after the loop finishes.

latencies = [20, 75, 100, 140, 200, 45, 110]
low_count = 0
moderate_count = 0
high_count = 0

for latency in latencies:
    if latency < 50:
        low_count += 1
              
    if (latency >= 50) and (latency <= 100):
        moderate_count += 1 
               
    if latency > 100:
        high_count += 1
               
print(f"Low: {low_count}")
print(f"Moderate: {moderate_count}")
print(f"High: {high_count}")

# Write a program using a for loop to count values in these categories:
# 1. Low: less than 5.
# 2. Moderate: from 5 to 10, including both.
# 3. High: greater than 10.
# Also calculate the sum of the moderate values. Print all four results with clear labels after the loop finishes.

packet_losses = [0, 3, 5, 8, 10, 15, 2]
low_count = 0
moderate_count = 0
high_count = 0
calc_sum = 0

for loss in packet_losses:
    if loss < 5:
        low_count += 1
              
    if (loss >= 5) and (loss <= 10):
        moderate_count += 1
        calc_sum += loss
               
    if loss > 10:
        high_count += 1
               
print(f"Low: {low_count}")
print(f"Moderate: {moderate_count}")
print(f"Sum of moderate values: {calc_sum}")
print(f"High: {high_count}")