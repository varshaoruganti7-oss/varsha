#BREAK:
#(used to stop the loop completly when a condition is met).

for number in range(1,10):
    if number == 5:
        print("breaking the loop at number 5")
        break
    print("Number:",number)