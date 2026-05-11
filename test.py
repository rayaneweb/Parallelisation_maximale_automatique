from maxpar import Task, TaskSystem


X = None
Y = None
Z = None


def runT1():
    global X
    X = 4

def runT2():
    global Y
    Y = 5

def runTsomme():
    global X, Y, Z
    Z = X + Y


t1 = Task()
t1.name = "T1"
t1.writes = ["X"]
t1.run = runT1

t2 = Task()
t2.name = "T2"
t2.writes = ["Y"]
t2.run = runT2

tSomme = Task()
tSomme.name = "somme"
tSomme.reads = ["X", "Y"]
tSomme.writes = ["Z"]
tSomme.run = runTsomme


t1.run()
t2.run()
tSomme.run()

print("X =", X)
print("Y =", Y)
print("Z =", Z)



s1 = TaskSystem(
    [t1, t2, tSomme],
    {"T1": [], "T2": ["T1"], "somme": ["T1", "T2"]}
)

print(s1.tasks)

print(s1.interfere(t1, t2))
print(s1.interfere(t1, tSomme))
print(s1.interfere(t2, tSomme))
print(s1.maxDependencies)
print(s1.getDependencies("T1"))
print(s1.getDependencies("T2"))
print(s1.getDependencies("somme"))
s1.runSeq()
print("Z =", Z)
X = None
Y = None
Z = None

s1.run()
print("Z =", Z)
s1.draw()
s1.detTestRnd(globals())
s1.parCost()
try:
    t1bis = Task()
    t1bis.name = "T1"
    s2 = TaskSystem([t1, t1bis], {"T1": []})
except ValueError as e:
    print(e)

try:
    s3 = TaskSystem([t1], {"T1": ["T99"]})
except ValueError as e:
    print(e)

try:
    s4 = TaskSystem([t1, t2], {"T1": ["T2"], "T2": ["T1"]})
except ValueError as e:
    print(e)

try:
    tA = Task()
    tA.name = "A"
    tA.writes = ["X"]

    tB = Task()
    tB.name = "B"
    tB.reads = ["X"]

    s_bad = TaskSystem([tA, tB], {"A": [], "B": []})
except ValueError as e:
    print(e)