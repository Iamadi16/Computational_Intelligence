import matplotlib.pyplot as mplt

w = [0 , 0]
b = 0
x = [(1,1) , (1,-1) , (-1,1) , (-1,-1)]
t = [1 , -1 , -1 , -1]
        
for i in range(len(x)):
    for j in range(len(x)):
        if t[j] == 1:
            mplt.scatter(x[j][0], x[j][1], color="red")
        else:
            mplt.scatter(x[j][0], x[j][1], color="black")

    w[0] = w[0] + x[i][0] * t[i]
    w[1] = w[1] + x[i][1] * t[i]
    b = b + t[i]

    x_n = [-2 , 2]
    if w[1] != 0:
        y = [-(w[0] * a + b) / w[1] for a in x_n]
        mplt.plot(x_n, y, label=f"Step {i+1}")

    mplt.xlim(-3,3)
    mplt.ylim(-3,3)

    mplt.xticks(range(-3, 4, 1))
    mplt.yticks(range(-3, 4, 1))

    mplt.axis("equal")
    mplt.xlabel("x1")
    mplt.ylabel("x2")
    mplt.grid(True)
    mplt.title(f"Step {i+1}")
    mplt.show()

#input->bipolar output->bipolar
x1 = int(input("enter x1: "))
x2 = int(input("enter x2: "))

if x1 != -1 and x1 != 1:
    print("first input is invalid")
elif x2 != -1 and x2 != 1:
    print("second input is invalid")
else:
    NetInput = x1 * w[0] + x2 * w[1] + b
    if NetInput >= 0:
        y_out = 1
    else:
        y_out = -1

    print(w, b)
    print(y_out)