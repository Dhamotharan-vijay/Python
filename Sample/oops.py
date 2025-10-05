'''class Student:
    def test(self):
        print(id(self))
        return self.name + self.module
    
    def test1(self,marks):
        print(id(self))
        return self.name + self.module +  " _"  + str(marks) 
'''

# ===========================================================  
#test
'''s1 = Student()
s1.name= 'dhamo'
s1.module='dsml'
s2 = Student()
s2.name= 'tharan'
s2.module='dsml'
print(s1.test()) #dhamodsml
print(id(s1)) #1368544295504
print(id(s2))
print(s2.test())'''

'''2825106995920 #s1 shelf id
dhamodsml
2825106995920 s1 id
2825106996432 s2 shelf id 
2825106996432 s2 id
tharandsml'''
# =========================================================== 
#test1
'''def test1(self,marks):
        print(id(self))
        return self.name + self.module +  " _"  + str(marks) 
 
s3 = Student()
s3.name= 'dhamo'
s3.module='dsml'
print(s3.test1(80))'''
# =========================================================== 
# python just store the object value in first variable 
# self is not a keyword 
#python automatically passs obj as an arg
'''class D():
    def self_not_a_keyword(dhamo,self):
        return dhamo.name + self
d1=D()
d1.name='dhams'
print(d1.self_not_a_keyword('tharan'))'''
# =========================================================== 
#_init_
'''class Student():
    def __init__(self,name,mark) -> None:
        self.name = name 
        self.mark=mark
        
    def stats(self):
        return self.name + str(self.mark)
s1=Student("dhamo",'90')
print(Student.stats(s1))
print(s1.stats())
'''
# constructor creates the obj and allocates memory & intializer intialise variables
# =========================================================== 
'''class A:
    counter=0
    def __init__(self) -> None:
        A.counter+=1
A()
obj_1=A()
if A():
    print(A.counter)'''
#===========================================================
class Car():
    def __init__(self,name,cost,mil):
        self.name=name
        self.cost=cost
        self.mil=mil
    def __str__(self):
        return str(self.name) + str(self.cost)
    
        
c1=Car('audi',30,10)
c2=Car('bmw',40,15)
print(c2)
#=========================================================
class Solution:
    # @param A : list of integers
    # @param B : list of list of integers
    # @return a list of integers
    def solve(self, A, B):
        n = len(A)
        pref = [0] * (n + 1)
        pref[0] = 1 if (A[0] % 2 == 0) else 0
        for i in range(1, n):
            if A[i] % 2 == 0:
                pref[i] = pref[i - 1] + 1
            else:
                pref[i] = pref[i - 1]
        ans = [0] * len(B)
        for i in range(len(B)):
            ans[i] = pref[B[i][1]] - (pref[B[i][0] - 1] if B[i][0] > 0 else 0)
        return ans
