with open('sample.txt', 'r') as f:
    with open('copy.txt' , 'w') as e:
        for line in f:
            e.write(line)
