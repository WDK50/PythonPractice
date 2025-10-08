import re
aquarium = 'Because of problems with her eyesight, rey the African penguin had issues with swimming. That’s unusual for a penguin, and presented a big challenge for our aviculture team to help Rey overcome her hesitancy. Slowly and steadily, we trained her to be comfortable feeding in the water like the rest of the penguin colony. The aviculturists also trained Rey to accept daily eye drops from them as part of her special health care. Rey already had good relationships with some staff, and was comfortable with them handling her. Senior Aviculturist Kim Fukuda says the team built on those bonds to get Rey used to receiving the eye drops. "She knows the routine," Kim says. "I usually give her the eye drops in one area of the exhibit after all the penguins get their vitamins. When that happens, she runs over there and waits for me." Rosa, our oldest sea otter, has very limited eyesight, among other health issues. The sea otter team had already trained Rosa so they could examine her eyes, and built on that trust to include administering the eye drops she needs.'
text = "Sixty-six undergraduate students from an urban college in New York City participated in this study. Students participated in this research study as part of a requirement for a class. Nineteen participants were excluded from the study for meeting one or more exclusion criteria including not completing the sentence unscrambling task, not providing ratings for each of the traits, or failing either one of the two attention checks, leaving the total number of eligible participants at forty-seven. Participants included 36 women aged 18 to 52 years old (M = 20.52, SD = 6.97), 10 men aged 18 to 28 years old (M = 23.5, SD = 12.36), and one individual who did not disclose their sex."
# To extract all occurrences of Rey from the text
rey_occurences = "Rey"
result = re.findall(rey_occurences, aquarium)
result2 = re.findall(rey_occurences, aquarium, flags=re.IGNORECASE)
print(result)
print(result2)

sea_animals= "Rey|Rosa"
result3 = re.findall(sea_animals,aquarium,flags=re.IGNORECASE)
print(result3)

gifts = "\
Basketball    2    25.63\
Tshirt     4   53.92\
Sneakers   ak47 1    30.58\
Mask    10   80.54\
GiftCard    2    50.00"
words = '[a-z]+'
res = re.findall(words,gifts,flags=re.IGNORECASE)
print(res)

numbers = r"\d+"
numres = re.findall(numbers,text)
print(numres)

all_numbers = r"(?:\d+\.\d*|\.\d+|\d+)"
numdec = re.findall(all_numbers,text)
print(numdec)

quotes='"(.*?)"'
resquote = re.findall(quotes,aquarium)
print(resquote)

# re.match()
import re

colors = ["red rose", "ruby red", "pink peony"]

for element in colors:
    m = re.match(r"(r\w+)\s+(r\w+)", element)
    if m:
        print(m.groups())

# re.search()
patterns = ['penguin', 'Rosa']
aquarium_short = "Because of problems with her eyesight, rey the African penguin had issues with swimming."
for pattern in patterns:
    print('Looking for "%s" in "%s" = ' % (pattern, aquarium_short), end=" ")

    if re.search(pattern, aquarium_short):
        print("Match was found")
    else:
        print("No match was found")

