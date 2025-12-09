# Accesing my input data
with open('day_1/input.txt', 'r') as file:
    # my starting point
    start_point = 50

    # # testing variable
    # test_locks = ['L68','L30','R48','L5','R60','L55','L1','L99','R14','L82']
    
    # A list to store my results
    answers = []

    # checking the direction each rotations is pointing
    # for lock in test_locks:
    for lock in file:
        steps = int(lock[1:])
        direction = lock[0]

        # if we are told to move left
        if direction == 'L' :
            # if our direction is less than the starting point gotten from the last pick/combo
            if steps < start_point: start_point = start_point - steps

            # if our direction is greater than the starting point gotten from the last pick/combo
            else: start_point = 100 - (steps - start_point)

        # if we are told to move left - I only added because if we move towards the right and it is greater than 99, we can easily curb it by subtracting zero from it
        if direction == 'R': 
            start_point = steps + start_point
        
        # When the number we get is greater than 99, we trim it
        if start_point < 0: start_point = 100 - start_point
        if start_point > 99: start_point = start_point % 100
        
        answers.append(start_point)
    
    # I was instructed to find the number of zeroes that formed a starting point
    print(answers.count(0))