import pandas as pd
student = pd.read_csv("student.csv")
print(student)
# split input and output
x=student.iloc[:,:-1].values
print(x)
y=student.iloc[:,-1].values
print(y)
# initialize hypothesis none
hypoyhesis=None
# perform loop
for i in range(len(x)):
    # take positive output value
    if y[i]=="pass":
        if hypoyhesis is None:
            hypoyhesis=x[i].copy()
        else:
            for j in range(len(hypoyhesis)):
                if hypoyhesis[j]!=x[i][j]:
                    hypoyhesis[j]='?'
print("record",i+1);
print("hypothesis:",hypoyhesis)
print("-----------------------------------")
print("final hypothesis:",hypoyhesis)

