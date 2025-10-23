def dessiner_rectangle(height, width):
    for i in range(height):
        if i == 0 or i == height - 1:
            print("|" + "-" * (height - 1)+ "|")
        else:
            if i > 0:
                print("|" + " "*(width-1)+ "|")
        


dessiner_rectangle(8,8)