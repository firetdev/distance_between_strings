# Just the actual functions

alphabet = "abcdefghijklmnopqrstuvwxyz"

# Distance between two letters
def letter_distance(a, b):
    count = 0
    counting = False

    for i in alphabet:
        if not counting:
            if i == a or i == b:
                counting = True
        else:
            count += 1
            if i == a or i == b:
                return count
    
    return 0  # If same letter

# Distance between two strings
def string_distance(s1, s2):
    distance = 0

    len1 = len(s1)
    len2 = len(s2)

    # Distance adjustment for difference in size
    if len1 > len2:
        distance += 12 * (len1 - len2)
        s1 = s1[:len2]
    elif len2 > len1:
        distance += 12 * (len2 - len1)
        s2 = s2[:len1]
    
    # Distance between characters
    for i in range(len(s1)):
        distance += letter_distance(s1[i], s2[i])
    
    return distance