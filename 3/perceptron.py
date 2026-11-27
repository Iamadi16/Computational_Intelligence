w = [0 , 0]
b = 0
x = [(1,1) , (1,0) , (0,1) , (0,0)]
t = [1 , -1 , -1 , -1]
alpha = 1
teta = 0.2

while True:
    changed = False

    for i in range(len(x)):
        y_ni = x[i][0] * w[0] + x[i][1] * w[1] + b

        if y_ni > teta:
            y = 1
        elif y_ni < -teta:
            y = -1
        else:
            y = 0

        if y != t[i]:
            w[0] += alpha * x[i][0] * t[i]
            w[1] += alpha * x[i][1] * t[i]
            b += alpha * t[i]
            changed = True

        # print("weights:", w)
        # print("bias:", b)

    if not changed:
        print("Done")
        break

x1 = int(input("enter x1: "))
x2 = int(input("enter x2: "))

if x1 != 0 and x1 != 1:
    print("first input is invalid")
elif x2 != 0 and x2 != 1:
    print("second input is invalid")
else:
    NetInput = x1 * w[0] + x2 * w[1] + b
    if NetInput >= 0:
        y_out = 1
    else:
        y_out = -1

    print(w, b)
    print(y_out)