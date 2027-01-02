import pandas as pd
loan_data = pd.read_csv("loan_data.csv")
print(loan_data)
# split input and output
x=loan_data.iloc[:,:-1].values
print(x)
y=loan_data.iloc[:,-1].values
print(y)
# initialize hypothesis none
hypoyhesis=None
# perform loop
for i in range(len(x)):
    # take positive output value
    if y[i]=="yes":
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



