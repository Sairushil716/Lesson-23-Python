def squared(x):
    squared=x*x
    return squared

list1=[1,2,3,4,5,6,7,8,9,10]

abc=list(map(squared,list1))

print(abc)
