import pandas as pd
movie = pd.read_csv("movie_data.csv")
print(movie)
# split input and output
x=movie.iloc[:,:-1].values
print(x)
y=movie.iloc[:,-1].values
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

