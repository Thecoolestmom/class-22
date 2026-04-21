#sets and arrays <--- very IMPORTANT
myset={1,2,3}
print(myset)
#same type of data
yourset={1.0,"hello!",(1,2,3)}
print(yourset)
hisset={1,1,2,2,3,"wemmbu"}
print(hisset)
nunyabuisness=set([1,2,3,3,2,1,])
print(nunyabuisness)
tyranny=set(["iteration_unstable",1,2,3,7,8,9])
print(tyranny)
tyranny.pop()
print(tyranny)
#activity 2
nananana={"red","blue","purple","green","yellow"}
print(nananana)
yowaimo={"violet","magenta","black","purple","cyan"}
print(yowaimo)
print("intersection of two sets")
x=nananana.intersection(yowaimo)
print(x)


#activity 3
import array as arr

prop=arr.array("H",[1,2,3,4,5,6,7,1])
print(prop)
print("number of 1 in the array is "+str(prop.count(1)))
prop.reverse()
print(prop)

