# Write all content of a given file into a new file by skipping line number 5

with open ("text.txt", 'r') as fp:

# here with file ko safely open karta hai aur block complete hone par automatically close kar deta hai.
# readlines() file ki saari lines ko read karke ek list bana deta hai.
    lines = fp.readlines()

with open ("new.txt",'w') as fp:
# Agar new.txt exist nahi karti toh Python automatically create kar dega.
# Agar pehle se exist karti hai toh uska purana content delete karke naya content likhega.
    count =0
    for line in lines:
        if count == 4:
            count+=1
            continue
        else:
            fp.write(line)
        count+=1