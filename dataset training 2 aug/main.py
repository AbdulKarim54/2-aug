import pandas as pd

r=pd.read_csv("rotten_tomatoes.csv")
z=len(r)
start=input("Type 's' to start adding data and 'q' to quit ")
while  True :
    if start == "q":
        break
    else :
        Text=input("Enter the text you want to add in your specific Dataset : ")

        r.loc[z,"text"]=Text
        r.to_csv("rotten_tomatoes.csv",index=False)
        z=z+1
print(r)