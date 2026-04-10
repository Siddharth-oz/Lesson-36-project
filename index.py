def prob_a_and_b(white, total):
    prob_a = white / total
    prob_bga = white / total
    prob_AandB = prob_a * prob_bga
    return round(prob_bga, 3)

red = 1
blue = 6
white = 3
total = red + blue + white

print('Probability that the second ball is white given the first was white:')
print(prob_a_and_b(white, total))