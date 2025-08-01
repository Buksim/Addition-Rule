def Probability_A_or_B(A, B, All_Possible_Outcomes):
    # Probability Of Event A
    Probability_A = len(A)/len( All_Possible_Outcomes)

    # Probability Of Event B
    Probability_B = len(B)/len( All_Possible_Outcomes)

    # Intersection Of Event A and B
    Intersection = A.intersection(B)

    # Probability Of Intersection Of Events A and B
    Probability_Intersection = len(Intersection)/len(All_Possible_Outcomes)

    # Add Retur Statement Here
    return (Probability_A + Probability_B - Probability_Intersection)

# Rolling a Dice Once and Getting an Even Number or an Odd Number
Even_Numbers = {2, 4, 6, 8, 10}
Greater_Than_2 ={3, 4, 5, 6, 7, 8, 9, 10}
All_Possible_Rolls = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# Call Function For Final Result
print('Probability Of Getting an Even Number or a Number Greater Than 2')
print(Probability_A_or_B(Even_Numbers, Greater_Than_2, All_Possible_Rolls))