import psycopg2
from datetime import datetime

conn=psycopg2.connect(
    host="localhost",
    database="pharmacy",
    port=5432,
    user="postgres",
    password="918230757u"

)

cursor=conn.cursor()


cursor.execute('''create table if not exists users(
id serial primary key,
tg_id varchar (30) unique,               
username varchar(50),
fullname varchar(50),
password varchar(30),
is_admin bool,
created_at date                                             
)
''')


cursor.execute('''create table if not exists products(
id serial primary key, 
name varchar(50),
description varchar(50),
price numeric(10,2),
quantity int,
created_at date                                                           
)
''')


cursor.execute('''create table if not exists cart(
id serial primary key, 
user_id int references users(id),
product_id int references products(id),
quantity int,
created_at date                                                           
)
''')


cursor.execute('''create table if not exists orders(
id serial primary key, 
user_id int references users(id),
cart_id int references cart(id),
total_price numeric(10,2),
status varchar(30),               
created_at date                                                           
)
''')



conn.commit()

class  User():
    def __init__(self,tg_id,username,fullname,password,date):
        self.tg_id = tg_id
        self.username=username
        self.fullname=fullname
        self.password=password
        self.date = date
    
    async def save(self):
        cursor.execute('''
        insert into users (tg_id, username, fullname, password, created_at) values (%s, %s, %s, %s, %s)''', (self.tg_id, self.username, self.fullname, self.password, self.date))
        conn.commit()
    
    @staticmethod
    def get_all(username,password):
        data=None
        cursor.execute('select * from users where username=%s and password=%s',(username,password))
        data=cursor.fetchone()
        return data


class Products():
    def __init__(self,name=None,description=None, price=None, quantity=None,date=None, id=None):
        self.id = id
        self.name = name
        self.description = description
        self.price = price 
        self.quantity = quantity
        self.date = date
    async def save(self):
        cursor.execute(''' insert into products (name, description, price, quantity, created_at) values (%s, %s, %s, %s, %s) returning id ''', (self.name, self.description, self.price, self.quantity, self.date))
        self.id = cursor.fetchone()[0]
        conn.commit()

    
    async def new_update(self):
        cursor.execute('''update products set name=%s, description=%s, price=%s, quantity=%s, created_at=%s where id=%s''', (self.name, self.description, self.price, self.quantity, self.date, self.id))
        conn.commit()

    async def delete(self):    
        cursor.execute('delete from products where id=%s', (self.id,))
        conn.commit()    
    @staticmethod
    def get_all():
        data=None
        cursor.execute('select * from products')
        data=cursor.fetchall()
        return data   

class Cart():
    def __init__(self, id = None,user_id = None, product_id = None, quantity = None, created_at = None):
       self.id = id
       self.user_id = user_id
       self.product_id = product_id
       self.quantity = quantity
       self.created_at = created_at 

    async def save(self):
        cursor.execute(''' insert into products (user_id, product_id, quantity, created_at) values (%s, %s, %s, %s) returning id ''', (self.user_id, self.product_id, self.quantity, self.created_at))
        self.id = cursor.fetchone()[0]
        conn.commit()

    @staticmethod
    def get_id(product_id):
        cursor.execute("select * from products where id = %s", (product_id,))
        product = cursor.fetchone()
        return product
    
    @staticmethod
    def get_all():
        data=None
        cursor.execute('select * from products')
        data=cursor.fetchall()
        return data 
