"""
N= int(input())
if N < 2 or N > 5:
    print("Invalid input")
    exit()
a=[]
for i in range(N):
    name=input()
    score= float(input())
    a.append([name, score])

sort=[]

min= a[0][1]
secmin= a[0][1]
for i in a:
    if i[1] < min:
        secmin= min
        min= i[1]

for i in a:
    if i[1] == secmin:
        sort.append(i[0])

sort.sort()
for i in sort:
    print(i)
"""
"""
def is_leap(year):
    leap = False
    
    if (year%4==0):
        if(year%100==0):
            if(year%400==0):
                leap=True
        else:
            leap=True
    return leap

year = int(input())
print(is_leap(year))
"""
"""
if __name__ == '__main__':
    n = int(input())
    i=1
    while i<=n:
        print(i,end="")
        i+=1
"""
"""
N= int(input())
snippet=""
for i in range(N):
    snippet+= input()

for i in range(len(snippet)):
    if (snippet[i]=='<'):
        part= snippet[i:]
        partend= part.find('>')
        tag= part[1:partend]
        spaces=tag.count(" ")
        if(tag[0]=='/'):
            print("End   :",tag[1:])
        elif(spaces==0):
            print("Start :",tag)
        elif(tag[-1]=='/'):
            print("Empty :",tag[:-2])
        else:
            words= tag.split()
            print("Start :",words[0])
            words.pop(0)
            for attr in words:
                equalpos= attr.find('=')
                if(equalpos!=-1):
                    print("->",attr[0:equalpos],">",attr[equalpos+2:len(attr)-1])
                else:
                   print("->",attr,"> None")    
"""

# def minion_game(string):
#     length= len(string)
#     scC=0
#     scV=0
#     for i in range(1,length+1):
#         score= sc(i,string)
#         scC+=score[0]
#         scV+=score[1]
#     if(scC==scV):
#         print("Draw")
#     elif(scC>scV):
#         print("Stuart",scC)
#     elif(scV>scC):
#         print("Kevin",scV)

# def sc(n,string):
#     substrC=[]
#     substrV=[]
#     for i in range(len(string)-n+1):
#         sub= string[i:i+n]
#         if(string[i]=='A' or string[i]=='E' or string[i]=='I' or string[i]=='O' or string[i]=='U'):
#             substrV.append(sub)
#         else:
#             substrC.append(sub)
#     sc=[len(substrC),len(substrV)]
#     print(sc)
#     return sc



# if __name__ == '__main__':
#     s = input()
#     minion_game(s)
    
# def minion_game(string):
#     vowel = {'A','E','I','O','U'}
#     kevin = 0
#     stuart = 0
#     lenth = len(string)
#     for i in range(0,lenth):
#         if string[i] in vowel:
#             kevin += lenth - i
#         if string[i] not in vowel:
#             stuart += lenth - i
    
#     if kevin > stuart:
#         print('Kevin ' + str(kevin))
#     elif kevin == stuart:
#         print('Draw')
#     elif kevin < stuart:
#         print('Stuart ' + str(stuart))

# if __name__ == '__main__':
#     s = input()
#     minion_game(s)        

# class test:
#     a=1
#     b=2
    # def __init__(self,a,b):
    #     self.a=a
    #     self.b=b
#     def showtest(self):
#         print("test=",self.a,self.b)

# class test2(test):
#     a=2
#     def show(self):
#         print("test2=",self.a,self.b)

# abc1=test()
# abc2=test2()
# abc1.showtest()

# dict= {
#     "a" : 1,
#     "b" : 2
# }
# list=[]
# list+=dict
# print(list)

# list=[{"a" : 1, "b" : 2}]
# list[0]["a"]="b"
# print(list)

"""
class abcd:
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]

e=abcd()
e.name="Mohd Saquib"
print(e.fname)
"""





