import sqlite3
conn=sqlite3.connect("demo.db")
cursor=conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
id integer primary key autoincrement,
username Varchar(30),
password TEXT

)

''')

cursor.execute('''
  create table if not exists tasks(
     id integer primary key autoincrement,
     name varchar(30),
     des TEXT,
     user_id integer,
     foreign key (user_id) references users(id)
  )
''')

def registration():
    conn=sqlite3.connect("demo.db")
    cursor=conn.cursor()
    username=input("Enter the username:")
    password=input("Enter the password:")
    cursor.execute('''
    insert into users(username,password)
    values(?,?)

   ''',(username,password) )
    print("Successfully Registered")
    conn.commit()

def login():
    conn=sqlite3.connect("demo.db")
    cursor=conn.cursor()
    username=input("Enter the username:")
    password=input("Enter the password:r")
    cursor.execute('''
      select id from users where username=? and password=?
 
    
    ''',(username,password))

    user_data=cursor.fetchone()   
    if user_data:
        return user_data[0]
    else:
        print("User not exists")
    conn.commit()
    conn.close()







def addtasks():
    conn=sqlite3.connect("task.db")
    cursor=conn.cursor()
    tname=input("enter taskname:")
    tdes=input("enter des")
    cursor.execute('''
              INSERT INTO Tasks (name,des)
              VALUES(?,?)

              ''',(tname,tdes))

    conn.commit()
    conn.close()
    print("Tasks added")
def viewtasks():
    conn=sqlite3.connect("task.db")
    cursor=conn.cursor()
    cursor.execute('''
            select * from TASKS 
            ''')
    data=cursor.fetchall()
    if data :
        print("Tasks found")
        for i in data:

            print(f"{i[0]}____taskname {i[1]}___taskdes {i[2]}")
    else:
        print("Tasks not found.Add tasks")

    conn.commit()
    conn.close()
def searchtasks():
 
  conn=sqlite3.connect("task.db")
  cursor=conn.cursor()
  tid=int(input("enter task id:"))
  cursor.execute('''
            SELECT * FROM tasks where id=?
  ''',(tid,))

  task=cursor.fetchone()
  if task:
      print("task found")
      print(f"{task[0]}, {task[1]},{task[2]}")
  else:
      print("no such task")

  
def edittasks():
    conn=sqlite3.connect("task.db")
    cursor=conn.cursor()
    t_id=int(input("enter task id:"))
    tname=input("enter the new name:")
    tdes=input("enter new task des:")
    cursor.execute('''
        update TASKS set name=?,des=? where id=?
    ''',(tname,tdes,t_id))
    conn.commit()
    print("Task updated")
    conn.close

def deltask():
    conn=sqlite3.connect("task.db")
    cursor=conn.cursor()
    t_id=int(input("enter task id:"))
    ch=input(f"Are you sure you want to delete the task of {t_id}? \n y/n......")

    if ch=="y":
        cursor.execute('''
             DELETE FROM TASKS where id=?
              ''',(t_id,))
        conn.commit()
        print("Task deleted")
    else:
        print("cancelled")

             
             
                                        

  

  






def sub(user_id):
    print("Welcome to task management")
    while True:
        ch=int(input("Enter your choice\n1.add task,\n2.view task,\n 3.searchtasks,\n 4. edit task \n 5.delete task \n 6.exit"))
        if ch==1:
            addtasks()
        elif ch==2:
            viewtasks()
        elif ch==3:
            searchtasks()
        elif ch==4:
            edittasks()
        elif ch==5:
            deltask()
        elif ch==6:
            break
        else:
            print("Invalid option")

def main():
    while True:
       choice=int(input("Enter your choice \n1.registration\n2.login\n3.Exit"))
       if choice==1:
        registration()
       elif choice==2:
        user_id=login()
        if user_id:
            print(user_id)
            sub(user_id)
       elif choice==3:
          break

       else:
        print("Invalid option")

main()





