import json
import os
json_file = "database.json"

#-----------------------------Important Functions -------------------------------

# Read DataBase
with open (json_file , "r") as f :
 full_data =json.load(f)
 data_User = full_data[0]
 users_list = full_data[0].get("User_info" , [])

# Save data
def save_data():
    with open(json_file, 'w') as f:
        json.dump(full_data, f, indent=4)

#find user
def find_user(username, users_list):
   
    for user in users_list:
        if user["username"] == username:
            return user
    return None

#-------------------------------------sign up-------------------------------------
def sign_up():
    
    print("--- Create New Account ---")
    
    while True :
        username = input("Enter Your username : ")
        
        if find_user(username, users_list):
            print("Username is Used , Try Another one")
        else:
            break

    password = input("Enter Password : ")
    
    while True:
     initial_balance = float(input("Enter your  initial balance :"))
     if(initial_balance <=0):
       print("Enter a positive number ")
     else:
         break

    print(f"Your account has been Created Successfully {username}")
    #Save New data
    User_new_data = {
        "username": username,
        "password": password,
        "balance": initial_balance
    }

    data_User["User_info"].append(User_new_data)

    with open("database.json", "w") as f:
        json.dump(full_data , f, indent=4)
     
#---------------------------------------------------------------------------------------------
#-------------------------------------Login---------------------------------------------------

def log_in():
    print("--- Login ----")
    
    while True :
     
     username = input("Enter Your User_name : ")
     password = input("Enter Your password : ")

    #check user from database
     user =find_user(username, users_list)
     if not (user and user["password"] == password) :
        print(" Username or password is wrong ")
     else:
        print(f"Welcom back {username}")
        return username
     
#---------------------------------------------------------------------------------------------
#-------------------------------------Deposite-----------------------------------------------

def deposit (username):
   deposit_data = full_data 
   user = find_user(username , users_list)
   while True :
      D_Amount= float(input("Enter the amount you want to Deposite : "))
      if (D_Amount <=0):
         print("Enter A Positive aomunt ")
      else:
         user["balance"] += D_Amount
         save_data()
         print (f"Your Balance now is {D_Amount}")
         break
    
#---------------------------------------------------------------------------------------------
#-------------------------------------withdraw-----------------------------------------------

def withdraw(username):
   withdraw_data =full_data
   user = find_user(username , users_list)
   while True :
      W_Amount= float(input("Enter the amount you want to withdraw : "))
      if (W_Amount <=0):
         print("Enter A Positive aomunt ")
      else:
         if (W_Amount > user["balance"]):
            print(f" Failed to withdraw , Your balance is {user["balance"]}")
         else:
            user["balance"] -= W_Amount
            save_data()
            print(f""" Done 
                  your currently balance is {user["balance"]}
                """)
            break
#---------------------------------------------------------------------------------------------
#-------------------------------------Transfer-----------------------------------------------
def Transfer(sender_username):
    T_data = full_data
    
    # find the Reciver user
    while True:
     receiver_name = input("Enter the username you want to transfer to: ")

     sender = find_user(sender_username , users_list)
     Reciver = find_user(receiver_name ,users_list)  

     if receiver_name == sender_username:
            print("Error: You cannot transfer money to yourself.")
         
     elif not Reciver :
            print(f"Error: User '{receiver_name}' not found in our system.")
     else: 
        break
    # check the money before Transfer

    while True:
           T_amout = float(input("Enter the amount you want to transfer :"))       
           
           if(T_amout <= 0):
              print("Enter Positive amount ")

           elif (T_amout > sender["balance"]):
              print(f"""        Failed  
                    Your balance is {sender["balance"]}""")
           else :
              sender["balance"] -= T_amout
              save_data()
              Reciver["balance"] += T_amout
              save_data()
              print(f""" The process Done
                    your currently balance is {sender["balance"]}""")
              break
              

#-------------------------------------DashBoard-----------------------------------------------
def dashboard (username):
    dash_data = full_data
    user = find_user(username, users_list)

    while True :
        print(f"""---- Welcome MR . {username} 
                 Your Balance Now is {user["balance"]} $
                 1-  (Deposit)
                 2-  (Withdraw)
                 3-  (Transfer)
                 4- back
                 """)

        choice = input("Choose an option: ")
        
        if choice == "1":
            deposit(username)
        elif choice == "2":
            withdraw(username)
        elif choice == "3":
           Transfer(username)
        elif choice == "4":
            print("Logging out...")
            break
        else:
            print("Wrong Selection")

def main():
     
     while True:

      print("""
         1- Sign Up
         2- Login
         3- sign out
        ----choose 1 or 2 or 3 ----    
        """)
      choice = input(" choose 1 - 2 - 3 ")
      
      if (choice == "1"):
       sign_up()

      elif(choice == "2"):
        user = log_in()
        if user:
           dashboard(user)

      elif(choice == "3"):
        print(" SEE YOU SOON ^_^")
        break
      else:
         print(" Wrong Selection")
        
main()