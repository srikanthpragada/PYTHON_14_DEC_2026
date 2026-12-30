st = "programming is fun programming with python is even more fun"

words = st.split(" ")

freq = {}
for word in set(words):
    freq[word] = words.count(word)


print(freq)

