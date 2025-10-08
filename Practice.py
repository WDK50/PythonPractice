def lesser_of_two_evens(a, b):
    if a % 2 == 0 and b % 2 == 0:
        # Both numbers are even
        print(min(a, b))
    else:
        # one or both are odd
        print(max(a, b))

lesser_of_two_evens(4,6)
lesser_of_two_evens(4,7)
lesser_of_two_evens(3,3)


def animal_crackers(text):
    wordlist = text.lower().split()

    return wordlist[0][1] == wordlist[1][1]

# Check
print(animal_crackers('Levelheaded iELlama'))

def makes_twenty(n1, n2):
    if(n1+n2 == 20 or (n1 or n2 == 20)):
        return True
    else:
        return False

# Check
print(makes_twenty(30,20))


def old_macdonald(name):
    first_half = name[:3]
    second_half = name[3:]

    return first_half.capitalize() + second_half.capitalize()

print(old_macdonald('macdonald'))
print(old_macdonald('khawaja'))


def master_yoda(text):
    wordlist = text.split()
    reverse_word_list = wordlist[::-1]
    return ' '.join(reverse_word_list)

# Check
print(master_yoda('I am home alone'))


def almost_there(n):
    return (abs(100 - n) <= 10) or (abs(200 - n) <= 10)

print(almost_there(202))


def has_33(nums):
    for i in range(len(nums) - 1):
        # Check the current element and the one immediately after it
        if nums[i] == 3 and nums[i + 1] == 3:
            return True
    return False


# Example checks
print(has_33([1, 3, 3]))      # True   –– there is a 3 at index 1 and index 2
print(has_33([1, 3, 1, 3, 3]))   # False  –– the two 3s are separated
print(has_33([3, 1, 3]))      # False  –– no two 3s in a row


def paper_doll(text):
    result = ''

    for char in text:
        result += char * 5
    return result


# Check
print(paper_doll('Hello'))


def blackjack(a, b, c):
    if sum([a, b, c]) <= 21:
        return sum([a, b, c])
    elif 11 in [a, b, c] and sum([a, b, c]) - 10 <= 21:
        return sum([a, b, c]) - 10
    else:
        return 'BUST'


# Check
print(blackjack(5, 6, 11))


def summer_69(arr):
    total = 0
    adding = True

    for num in arr:
        if adding:
            if num == 6:
                # Hit a 6: stop adding until we see a 9
                adding = False
            else:
                # Normal number: add it
                total += num
        else:
            # We are in skip mode (we’ve seen a 6 and not yet a 9)
            if num == 9:
                # The 9 that ends the skip span — resume adding after this
                adding = True

    return total
print(summer_69([6,2,4,6,8,9]))


def count_primes(num):
    # Check for 0 or 1 input
    if num < 2:
        return 0
    primes = [2]
    x = 3
    while x <= num:
        for y in primes:
            if x % y == 0:
                x += 2
                break
        else:
            primes.append(x)
            x += 2
    print(primes)
    return len(primes)

print(count_primes(10))

def print_big(letter):
    patterns = {1:'  *  ',2:' * * ',3:'*   *',4:'*****',5:'**** ',6:'   * ',7:' *   ',8:'*   * ',9:'*    '}
    alphabet = {'A':[1,2,4,3,3],'B':[5,3,5,3,5],'C':[4,9,9,9,4],'D':[5,3,3,3,5],'E':[4,9,4,9,4]}
    for pattern in alphabet[letter.upper()]:
        print(patterns[pattern])

print_big('a')

