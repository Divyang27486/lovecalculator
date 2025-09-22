def calculate_love_score(name1, name2):
    name1 = name1.lower()
    name2 = name2.lower()
    word1 = "TRUE".lower()
    word2 = "love".lower()

    set1 = set(word1)
    count = 0
    count1 =0
    count2 =0
    count3 =0
    for i in name1:
        if i in set1:
            count += 1
    for i in name2:
        if i in set1:
            count1 += 1

    set2 = set(word2)
    for i in name1:
        if i in set2:
            count2 += 1

    for i in name2:
        if i in set2:
            count3 += 1
    count4 = count+count1
    count5 = count2+count3
    count6 =int(str(count4)+str(count5))
    print(count6)

calculate_love_score("TTaneya", "Gowri")
