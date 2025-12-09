# Accessing my input data
with open('day_1/input.txt', 'r') as file:
    # My starting point
    start_point = 50
    
    # A list to store my results
    answers = []

    # Checking the direction each rotation is pointing
    for lock in file:
        # Remove newline characters from each line
        lock = lock.strip()
        
        # Extract the number of steps and direction from each line
        steps = int(lock[1:])
        direction = lock[0]

        # If we are told to move left
        if direction == 'L':
            # Subtract steps and use modulo to wrap around if we go below 0
            start_point = (start_point - steps) % 100
        
        # If we are told to move right
        elif direction == 'R':
            # Add steps and use modulo to wrap around if we exceed 99
            start_point = (start_point + steps) % 100
        
        # Append the current position to our answers list
        answers.append(start_point)
    
    # I was instructed to find the number of zeros that formed a starting point
    print(answers.count(0))