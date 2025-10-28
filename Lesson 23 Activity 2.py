list1=[10,20,30,40,50,60,70,80,90,100]
list2=[100,200,300,400,500,600,700,800,900,1000]




for x,y in zip(list1[::-1],list2[::-1]):
    print(x,y)


for i in range(10,0,-1):
    print(i)
    if i==7:
        print("exit!")
        exit()



