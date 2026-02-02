import sys
def init_slambook():
    rows, cols=int(input("Please enter initial number of entries: ")),int(input("Please enter number of fields per entry: "))
    slambook = []
    print(slambook)
    for i in range(rows):
       print("\nEnter entry %d details in the following order (only):" % (i+1))
       print("NOTE:* indicates mandatory field")
       print("...........................................................")
       temp = []
       for j in range(cols):
           if j == 0:
               temp.append(str(input("Enter Name*: ")))
               if temp[j] == '' or temp[j] == ' ':
                   sys.exit("Name is a mandatory field. Exiting due to blank field...")
           if j == 1:
               temp.append(str(input("Enter Nickname: ")))
               if temp[j] == '' or temp[j] == ' ':
                   temp[j] = None
           if j == 2:
               temp.append(str(input("Enter Favorite Hobby*: ")))
               if temp[j] == '' or temp[j] == ' ':
                   sys.exit("Favorite Hobby is a mandatory field. Exiting due to blank field...")
           if j == 3:
               temp.append(str(input("Enter Favorite Memory: ")))
               if temp[j] == '' or temp[j] == ' ':
                   temp[j] = None
           if j == 4:
               temp.append(str(input("Enter Message for Future Self: ")))
               if temp[j] == '' or temp[j] == ' ':
                   temp[j] = None
       slambook.append(temp)
    return slambook
