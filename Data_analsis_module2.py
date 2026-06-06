# importing the libraries for the project pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# defining the function to display the individual rep data

def display_rep_info(rep_name):
    print(rep_name.upper())
    print(sales_reps_data[rep_name]) 
    print(sales_reps_data[rep_name][["Price / Unit","Number","Total"]].describe()) 
    print("\n") 
    print(f"Total number of products sold: {newdata['Number'][newdata['Sales Rep']==rep_name].sum()}")
    print(f"Total amount of products sold: {newdata['Total'][newdata['Sales Rep']==rep_name].sum()}")
    print("\n") 
    sales_reps_data[rep_name].plot(kind="bar",x="Date",y="Total", title=rep_name)
    plt.show()

# defining the function to display the menu of rep 

def repMenu():
    
    i=1
    for rep in sales_reps:
        print(f"{i}: {rep}")
        i += 1
    print("8. Exit")
    userChoice= int(input("\nChoose the rep by entering the index before their name: "))
    
    while userChoice not in range(1,8) and userChoice !=8:
        print("\nError: Invalid input, enter the index of the name!!! \n") 
        i=1
        for rep in sales_reps:
            print(f"{i}: {rep}")
            i += 1
        print("8. Exit")
        userChoice= int(input("\nChoose the rep by entering the index before their name: "))
    if userChoice in range(1,8):    
        return sales_reps[userChoice-1]
    else:
        return "exit"

# importing and reading my excel file from the same directory
# and creating a list of the various sales reps
newdata=pd.read_excel("sales_data_analysis.xlsx",skiprows=3)
sales_reps=[]
sales_reps_data={}
for salesrep in newdata["Sales Rep"]:
    if salesrep not in sales_reps:
        sales_reps.append(salesrep)


# Creating a new new individual data frame from the main data frame
most_sales=0
most_sales_rep=""
for salesrep in sales_reps:
    sales_reps_data[salesrep]=newdata[newdata["Sales Rep"]==salesrep]
    sales_reps_data[salesrep]=sales_reps_data[salesrep].drop(columns=["Sales Rep","Num"]).reset_index(drop=True)
    sales_sum= sales_reps_data[salesrep]["Total"].sum()
    if sales_sum > most_sales:
        most_sales=sales_sum
        most_sales_rep=salesrep


print(f'Sales Rep with the most sales is: "{most_sales_rep}" making a total amount of: "{most_sales}"\n')
repMenu_value=repMenu()
if repMenu_value != "exit":
    display_rep_info(repMenu_value)
else:
    print("closed")  


