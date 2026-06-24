import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "imran@123",
    database = "ExpenseTracker"
)

curser = conn.cursor()
# curser.execute("SELECT * FROM expences")


# for row in curser.fetchall():
#     print(row)

# conn.close()

while True:
    print("++++++++++++++++++expances tracker +++++++++++++++++++++++")
    print("1.Add Expense ")
    print("2.View Expenses ")
    print("3.Update Expense ")
    print("4.Delete Expense ")
    print("5.Search Expense ")
    print("6.Total Expense ")
    print("7.Monthly Report ")
    print("8.EXIT")
    choice = int(input("ENTER (1/2/3/4/5/6/7/8) to procede : "))

    if choice == 1:
        eid =int(input("ENTER EXPENCES ID : "))
        name = str(input("ENTER EXPENCES NAME : "))
        amount = float(input("ENTER PRICE OF THIS EXPENSE : "))
        category = input("ENTER EXPENSE CATEGORY : ")
        date = input("ENTER DATE (YYYY-MM-DD) : ")

        query = """ 
        INSERT INTO expences(ExpenseID,ExpenseTitle,Amount,Category,dateof)
        VALUES(%s, %s, %s, %s, %s)
        """
        value = (eid,name,amount,category,date)

        curser.execute(query,value)
        conn.commit()

        print("Student Added Successfully!")

    elif choice == 2:
        
        curser.execute("SELECT * FROM expences")
        rows = curser.fetchall()

        print("Number of records:", len(rows))

        for row in rows:
            print(row)
        input("\nPress Enter to continue...")
    elif choice == 3:
        eid = input("ENTER EXPENCE ID : ")
        print("1.CHANGE THE EXPANCE NAME ")
        print("2.CHANGE THE EXPANCE PRICE ")
        print("3.CHANGE THE EXPANCE CATEGORY")

        ch = int(input("enter choice(1/2/3) : "))

        if ch == 1:
            sid = int(input("Enter Expance ID: "))
            new_name = input("Enter new name for this expance : ")
            curser.execute(
                "UPDATE expences set ExpenseTitle = %s WHERE ExpenseID = %s",
                (new_name,sid)
            )
            conn.commit()
            print("Expense Updated Successfully!")
        elif ch == 2:
            sid = int(input("Enter Expance ID: "))
            new_price = input("Enter new price for this expance : ")
            curser.execute(
                "UPDATE expences set Amount = %s WHERE ExpenseID = %s",
                (new_price,sid)
            )
            conn.commit()
            print("Expense Updated Successfully!")
        elif ch == 3:
            sid = int(input("Enter Expance ID: "))
            new_category = input("Enter new category  for this expance : ")
            curser.execute(
                "UPDATE expences set Category = %s WHERE ExpenseID = %s",
                (new_category,sid)
            )
            conn.commit()
            print("Expense Updated Successfully!")
        else:
            print("invalid choice....")
            input("\nPress Enter to continue...")
    elif choice == 4:
        eid = int(input("enter product id to delete this expances : "))

        curser.execute(
            "DELETE FROM expences where ExpenseID = %s",
            (eid,)
            # f"DELETE FROM expences where ExpenseID = {eid}"
        )
        print("Deleted Successfully!")
        conn.commit()
    
    elif choice == 5:
        print("1. Search by Category")
        print("2. Search by Date")
        print("3. Search by Title")

        ch = int(input("enter choice to search items : "))

        if ch == 1:
            sCategory  = str(input("Enter Expance Category : "))
            curser.execute(
                "SELECT * FROM expences where Category = %s",
                (sCategory,)
            )
            rows = curser.fetchall()
            for row in rows:
                print(row)
        elif ch == 2:
            sdate = str(input("Enter Expance date : "))
            curser.execute(
                "SELECT * FROM expences where Dateof  = %s",
                (sdate,)
            )
            rows = curser.fetchall()
            for row in rows:
                print(row)
        elif ch == 3:
            name = str(input("Enter Expance name : "))
            curser.execute(
                "SELECT * FROM expences where ExpenseTitle = %s",
                (name,)
            )
            rows = curser.fetchall()
            for row in rows:
                print(row)
        else:
            print("invalid choice ")
        conn.commit()
    
    elif choice == 6:

        curser.execute(
            "SELECT SUM(Amount) from expences"
        )

        total = curser.fetchone()[0]

        print("THE TOTAL SUM OF ALL YOUR EXPENCES IS : ",total)
        input("\nPress Enter to continue...")

    elif choice == 7:
        print("the monhly expances are ")

        curser.execute(
            "SELECT MONTH(dateof), SUM(amount) FROM expences GROUP BY MONTH(dateof);"
        )

        data = curser.fetchall()
        for row in data:
            print(f"{row[0]} : ₹{row[1]}")
        input("\nPress Enter to continue...")

    else:
        print("Thank you have a nice day....!")
        break




