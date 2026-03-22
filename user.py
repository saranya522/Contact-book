import mysql.connector

con=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Saranya@5',
    database='atm_db'
)

cur=con.cursor()
while True:
    print('------ CONTACT BOOK ------')
    print('1. Add Contact')
    print('2. View Contacts')
    print('3. Search Contact')
    print('4. Delete Contact')
    print('5. Exit')


    ch=int(input('Enter Your Choice:'))


    if ch==1:
        name=input("Enter Name:")
        phn=input('Enter your phonee Number:')
        cur.execute("insert into cnt(name,phone) values(%s,%s)",(name,phn))
        con.commit()
        print("Contact Added Successfully!...")
    elif ch==2:
        cur.execute("select * from cnt")
        data=cur.fetchall()
        print('------ CONTACT LIST ------')

        for i in data:
           
            print(i[0],i[1],i[2])

    elif ch==3:
        search=input('Enter Name to Search:')
        cur.execute('select * from cnt where name=%s',(search,))
        data=cur.fetchall()

        if data:
            for i in data:
                print(i)
        else:
            print('Contact Not Found!...')
    elif ch==4:
        delete=input("Enter Name to delete:")
        cur.execute("delete from cnt where name=%s",(delete,))
        con.commit()
        print("Contact Deleted Successfully!...")
    elif ch==5:
        print("Thank You!.....")
        break
    else:
        print("Invalid choice")

    