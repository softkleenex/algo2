from queue import PriorityQueue


def findMinCostPath(cost, sx, sy, gx, gy):
    '''
    INPUT:
        cost: 2D array for cell costs
        sx, sy: x and y of the source
        gx, gy: x and y of the goal

    OUTPUT:
        (1) cost sum of the minimum-cost path, except the source
        (2) list of coordinates in the minimum-cost path
    '''
    return 0, []


def correctnessTest(func, input, expected_cost, expected_list, correct):
    print(f"{func.__name__}({input})")
    output = func(*input)
    print(f"output:{output}")
    cost, path = output
    if not (isinstance(cost, int) and 0 <= cost):
        print(f"Fail - the first token of the output must be an integer >= 0")
        correct = False
    elif not isinstance(path, list):
        print(f"Fail - the second token of the output must be a list")
        correct = False
    else:
        if expected_list is None:
            if expected_cost == cost: print("Pass")
            else:
                print(f"Fail - the output cost ({cost}) not match the expected cost ({expected_cost})")
                correct = False                            
        else:
            if expected_cost == cost and expected_list == path: print("Pass")
            else:    
                print(f"Fail - the output does not match the expected output ({expected_cost}, {expected_list})")
                correct = False                            
    print()    

    return correct


if __name__ == "__main__":
    '''
    Unit Test
    '''    
    print("Correctness test for midterm()")
    print("For each test case, if your answer does not appear within 5 seconds, then consider that you failed the case")
    print()
    correct = True

    correct = correctnessTest(findMinCostPath, ([[1, 1, 1],\
                                                 [1, 1, 1],\
                                                 [1, 1, 1]], 1, 1, 1, 1), 0, [(1, 1)], correct) 

    correct = correctnessTest(findMinCostPath, ([[1, 1, 1],\
                                                 [1, 1, 1],\
                                                 [1, 1, 1]], 0, 0, 2, 0), 2, [(0, 0), (1, 0), (2, 0)], correct)

    correct = correctnessTest(findMinCostPath, ([[1, 9, 1, 1],\
                                                 [1, 9, 1, 1],\
                                                 [1, 2, 1, 9],\
                                                 [9, 9, 1, 1]], 0, 0, 3, 3), 7, [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (3, 3)], correct)

    correct = correctnessTest(findMinCostPath, ([[1, 1, 9, 9, 9, 9],\
                                                 [1, 1, 1, 1, 9, 9],\
                                                 [9, 1, 9, 1, 1, 1],\
                                                 [9, 1, 1, 1, 9, 1],\
                                                 [9, 9, 9, 1, 1, 1]], 0, 0, 5, 4), 9, None, correct)
    # several minimum-cost paths exist (e.g., [(0, 0), (0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (3, 3), (3, 4), (4, 4), (5, 4)])

    correct = correctnessTest(findMinCostPath, ([[1, 2, 3, 4, 5, 6, 7, 8, 9],\
                                                 [9, 9, 9, 9, 9, 9, 9, 9, 9],\
                                                 [9, 8, 7, 6, 5, 4, 3, 2, 1],\
                                                 [9, 9, 9, 9, 9, 9, 9, 9, 9],\
                                                 [1, 2, 3, 4, 5, 6, 7, 8, 9]], 0, 0, 8, 4), 56, [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (8, 3), (8, 4)], correct)
    
    