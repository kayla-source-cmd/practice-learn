def count_letter(text, letter):
    count = 0
    maps = letter

    for hat in text:
        if hat == maps:
            count += 1

    return count 

print(count_letter("Banana", "a"))
print(count_letter("Mississippi", "s"))
print(count_letter("Python", "z"))
print(count_letter(" ", "a"))               
