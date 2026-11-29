'''Define a function display_words() that reads ebook.txt and returns a list of words containing fewer 
than four characters.'''

def display_words():
    f = open("e.txt", "r")
    s = f.read()
    words = s.split()
    result = []
    for i in words:
        if len(i) < 4:
            result.append(i)
    f.close()
    return result

print(display_words())
