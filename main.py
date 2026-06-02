from google import genai

client = genai.Client(api_key="AIzaSyDEmRLuxiuZLzd4cfzAmcdoSQLbyF-CQ2g")


print("API Setup Successful")

""" Question3 """


def fun_LLM(prompt, max_words):
    full_prompt = prompt + " Answer in plain English text only, no code, no equations, no formatting. Limit to " + str(
        max_words) + " words."

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=full_prompt
    )

    return response.text




""" Question4 """


def fun_TWords(s):
    count = 0
    in_word = False

    for ch in s:
        if ch != ' ' and not in_word:
            count += 1
            in_word = True
        elif ch == ' ':
            in_word = False

    return count

""" Question5 """

def fun_TCharacters(s):
    return len(s)

""" Question6 """

def fun_TLetters(s):
    count = 0
    for ch in s:
        if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
            count += 1
    return count

""" Question7 """

def fun_TSpaces(s):
    count = 0
    for ch in s:
        if ch == ' ':
            count += 1
    return count


""" Question8 """

def fun_TUniqueWords(s):
    words = []
    word = ""

    for ch in s:
        if ch != ' ':
            word += ch
        else:
            if word != "":
                word = word.lower()
                found = False
                for w in words:
                    if w == word:
                        found = True
                if not found:
                    words.append(word)
                word = ""

    if word != "":
        word = word.lower()
        found = False
        for w in words:
            if w == word:
                found = True
        if not found:
            words.append(word)

    return len(words)


""" Question9 """

def fun_TUniqueLetters(s):
    letters = []

    for ch in s:
        if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
            ch = ch.lower()
            found = False

            for l in letters:
                if l == ch:
                    found = True

            if not found:
                letters.append(ch)

    return len(letters)

""" Question10 """

import matplotlib.pyplot as plt

prompt = input("Enter your AI-related prompt: ")

output1 = fun_LLM(prompt, 150)

print("\nLLM Response:\n", output1)

output2 = fun_TWords(output1)
output3 = fun_TCharacters(output1)
output4 = fun_TLetters(output1)
output5 = fun_TSpaces(output1)
output6 = fun_TUniqueWords(output1)
output7 = fun_TUniqueLetters(output1)

print("\nOutputs:")
print("Words:", output2)
print("Characters:", output3)
print("Letters:", output4)
print("Spaces:", output5)
print("Unique Words:", output6)
print("Unique Letters:", output7)



def char_cluster_count(s):
    clusters = [0, 0, 0, 0, 0, 0]

    for ch in s:
        c = ch.lower()

        if c in ['a', 'b', 'c', 'd', 'e']:
            clusters[0] += 1
        elif c in ['f', 'g', 'h', 'i', 'j']:
            clusters[1] += 1
        elif c in ['k', 'l', 'm', 'n', 'o']:
            clusters[2] += 1
        elif c in ['p', 'q', 'r', 's', 't']:
            clusters[3] += 1
        elif c in ['u', 'v', 'w', 'x', 'y', 'z']:
            clusters[4] += 1
        elif ch in ['?', '!', '.', ':', ',', ';', ' ']:
            clusters[5] += 1

    return clusters


clusters = char_cluster_count(output1)
total = sum(clusters)

percentages = []
for c in clusters:
    percentages.append((c / total) * 100)

labels = ["A-E", "F-J", "K-O", "P-T", "U-Z", "Symbols"]

plt.bar(labels, percentages)
plt.xlabel("Character Clusters")
plt.ylabel("Percentage")
plt.title("Character Distribution")
plt.show()
