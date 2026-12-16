# book={"Ravi":98765,"Sita":91234,"Amit":99887}
# print(book["Sita"])

# d={"name":"Ravi"}
# print(d.get("city"))
# print(d.get("city","unknown"))

# d={"name":"ravi"}
# d["age"]=17
# d["name"]="Ravindra"
# print(d)

# a={"x":1,"y":2}
# b={"y":20,"z":30}
# a.update(b)
# print(a)

# d={"a":1,"b":2,"c":3,"d":4}
# x=d.pop("b")
# del d["c"]
# print(x)
# print(d)

# school={"ravi":{"maths":90,"cs":95},"sita":{"maths":80,"cs":99}}
# print(school["ravi"]["maths"])
# print(school["sita"]["cs"])

# n=10
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print()

# n=5
# for i in range(n):
#     print("*"*i)

# n=5
# for i in range(n,0,-1):
#     print("*"*i)

# n=8
# for i in range(1,n):
#     print(" "*(n-i),"* "*i)

# n=8
# for i in range(n,0,-1):
#     print(" "*(n-i),"* "*i)

# n=6
# for i in range(n):
#     print(" "*(n-i),"* "*i)
# for i in range(n,0,-1):
#     print(" "*(n-i),"* "*i)

n=5
for i in range(n):
        for j in range(n):
                if i==0 or i==n-1 or j==0 or j==n-1
                        print("*")
                else:
                        print(" ",end="")
                        print() 
                