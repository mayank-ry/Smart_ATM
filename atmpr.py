import mysql.connector
import os
from datetime import date
now = date.today()
os.system("cls")
db =mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Mayank@2007",
    database = "atm"
)
cursor = db.cursor()

print("----------Welcome To SBI Banking Service----------\n")

account_number = int(input("Enter Your A/c Number : "))
atm_pin = int(input("Enter Your Secret Pin : "))

cursor.execute("select * from cust_detail where account_number = %s and atm_pin=%s",(account_number,atm_pin))
user = cursor.fetchone()

atm_amt = 4514784

if user:
    cust_bal = int(f"{user[3]}")
    cust_name = f"{user[1]}"
    print(f"\n----------Again Most Welcome {cust_name}----------")
    print("\nServices :\n 1) Check Balance (C)\n 2) Withdraw Money (W) \n 3) Deposit Money (D) \n 4) Exit (Q)\n")
    user_input = input("Enter Button To Continue : ").upper()
    if user_input=="C":
        print(f"\n Dear {user[1]},\n Your Total Balance Is : {cust_bal}")
    elif user_input=="W":
        with_amt = int(input("Enter Amount To Withdraw (in rs.) : "))
        if with_amt<=atm_amt and with_amt<=cust_bal and with_amt>0:
             print(f"\nTransaction Of {with_amt} Completed Successfully\n")
             print(f"Thank You Dear {cust_name} !\n\n")
             remain_bal = cust_bal - with_amt
             cursor.execute("update cust_detail set cust_amt= %s where account_number= %s ",(remain_bal,account_number))
             db.commit()

             receipt = input("Do You Want Receipt (Y/N) : ").upper()
             if receipt=="Y":
                print(f"\n------Welcome To SBI Banking------\n\nDear {cust_name}\t\t\t\t{now}\nWithdrawn : {with_amt}\nRemaining Balance : {remain_bal}\n------ Thank You ! Visit Again ------")
             else:
                 print("------ Thank You ------")
        else:
            print("Enter A Valid Amount")
    elif user_input=="D":
        dep_money = int(input("Enter Money To Deposit : "))
        cust_bal +=dep_money
        cursor.execute("update cust_detail set cust_amt=%s where account_number=%s",(cust_bal,account_number))
        db.commit()
        receipt = input("Do You Want Receipt (Y/N) : ").upper()
        if receipt=="Y":
                print(f"\n------Welcome To SBI Banking------\n\nDear {cust_name}\t\t\t\t{now}\nDeposited : {dep_money}\nRemaining Balance : {cust_bal}\n------ Thank You ! Visit Again ------")
        else:
                 print("------ Thank You ------")


    elif user_input=="Q":
        print("------ Thank You ------")
    else:
        print("Please Enter A Button To Continue !")
else:
    print("Dear Customer ! You Are'nt A Verified Customer Of SBI\nThank You")
        
