import asyncio
from states import keys,bot,dp,Register,Login,keys2, ProductState, ProductStateUpdate,ProductStateDelete,keys3,AddProductToCart
from aiogram.filters import Command
from classes import User, Products,Cart
from aiogram.fsm.context import FSMContext
from aiogram import types,F
from datetime import datetime
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup

session={}
cart = {} 


@dp.message(Command('start'))
async def start(message:types.Message):
    await message.answer('hello choose your button',reply_markup=keys)


@dp.message(Command('register'))
async def register(message:types.Message,state:FSMContext):
    await message.answer('enter username')
    await state.set_state(Register.username)

@dp.message(Register.username)
async def get_username(message:types.Message,state:FSMContext):
    await state.update_data(username=message.text)
    await message.answer('enter fullname')
    await state.set_state(Register.fullname)

@dp.message(Register.fullname)
async def get_fullname(message:types.Message,state:FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer('enter password')
    await state.set_state(Register.password)

@dp.message(Register.password)
async def get_password(message:types.Message,state:FSMContext):
    await state.update_data(password=message.text)    
    data = await state.get_data()
    tg_id = message.from_user.id
    created_at = datetime.now()
    user = User(tg_id, data['username'], data['fullname'], data['password'], created_at)
    await user.save()
    await message.answer('you registered /login to login')
    await state.clear()  

@dp.message(Command('login'))
async def register(message:types.Message,state:FSMContext):
    await message.answer('enter username')
    await state.set_state(Login.username)

@dp.message(Login.username)
async def get_username(message:types.Message,state:FSMContext):
    await state.update_data(username=message.text)
    await message.answer('enter password')
    await state.set_state(Login.password)

@dp.message(Login.password)
async def get_password(message:types.Message,state:FSMContext):
    await state.update_data(password=message.text)
    data=await state.get_data()
    user=User.get_all(data['username'],data['password'])
    if user:
        user_id = user[0]
        is_admin = user[5]
        session[message.from_user.id] = {
        'username': user[1],
        'user_id': user[0],
        'is_admin': user[5]
        }
        print(session)
        if is_admin:
            await message.answer(f'Welcome admin {user[3]}',reply_markup=keys2)
        else:
            await message.answer(f'Welcome user {user[3]}',reply_markup=keys3)
        await state.clear()
        return 
    await message.answer('Not found')


@dp.message(Command('add'))
async def add(message:types.Message,state:FSMContext):
    try:
        user_data = session.get(message.from_user.id)

        if not user_data:
            await message.answer("/login to try")
            return

        if user_data['is_admin']:
            await message.answer("enter name of product:")
            await state.set_state(ProductState.name)
        else:
            await message.answer("You are not admin")
    except:
        await message.answer("/login at first")       

@dp.message(ProductState.name)
async def get_name(message:types.Message,state:FSMContext):
    await state.update_data(name=message.text)
    await message.answer('enter description of product')
    await state.set_state(ProductState.description)

@dp.message(ProductState.description)
async def get_desc(message:types.Message,state:FSMContext):
    await state.update_data(description=message.text)
    await message.answer('enter price of product')
    await state.set_state(ProductState.price)

@dp.message(ProductState.price)
async def get_price(message:types.Message,state:FSMContext):
    await state.update_data(price=message.text)
    await message.answer('enter quantity of product')
    await state.set_state(ProductState.quantity)

@dp.message(ProductState.quantity)
async def get_price(message:types.Message,state:FSMContext):
    await state.update_data(quantity=message.text)
    data=await state.get_data()
    created_at = datetime.now()
    product=Products(data['name'],data['description'],data['price'], data['quantity'], created_at)
    await product.save()
    await message.answer('product added')
    await state.clear() 

@dp.message(Command('get'))
async def get_all_product(message:types.Message):
    try:
        user_data = session.get(message.from_user.id)
        if not user_data:
            await message.answer("/login to try")
            return
        # print(user_data['is_admin'])
        if user_data['is_admin']:
            data=Products.get_all()
            for i in data:
                await message.answer(f'Product id: {i[0]} \n Product: {i[1]} \n Description: {i[2]}\n Price: {i[3]}$ \n Quantity: {i[4]}psc. \n Created at: {i[5]}')
        else:
            await message.answer("You are not admin")
    except:
        await message.answer("/login at first")  
        return
    
    
@dp.message(Command('update'))
async def update(message:types.message,state:FSMContext):
    try:
        user_data = session.get(message.from_user.id)

        if not user_data:
            await message.answer("/login to try")
            return

        if user_data['is_admin']:
            await message.answer("enter id of product:")
            await state.set_state(ProductStateUpdate.id)
        else:
            await message.answer("You are not admin")
    except:
        await message.answer("/login at first") 

@dp.message(ProductStateUpdate.id)
async def get_id(message:types.Message,state:FSMContext):
    await state.update_data(id=message.text)
    await message.answer('enter new name')
    await state.set_state(ProductStateUpdate.name)
    

@dp.message(ProductStateUpdate.name)
async def get_name(message:types.Message,state:FSMContext):
    await state.update_data(name=message.text)
    await message.answer('enter new description')
    await state.set_state(ProductStateUpdate.description)

@dp.message(ProductStateUpdate.description)
async def get_desc(message:types.Message,state:FSMContext):
    await state.update_data(description=message.text)
    await message.answer('enter new price')
    await state.set_state(ProductStateUpdate.price)

@dp.message(ProductStateUpdate.price)
async def get_price(message:types.Message,state:FSMContext):
    await state.update_data(price=message.text)
    await message.answer('enter new quantity')
    await state.set_state(ProductStateUpdate.quantity)

@dp.message(ProductStateUpdate.quantity)
async def get_quan(message: types.Message, state: FSMContext):
    await state.update_data(quantity=message.text)
    data = await state.get_data()
    created_at = datetime.now()
    product = Products(id=data['id'],name=data['name'],description=data['description'], price=data['price'],quantity=data['quantity'],date=created_at)
    await product.new_update()
    await message.answer('product updated')
    await state.clear()


@dp.message(Command('delete'))
async def delete_start(message: types.Message, state: FSMContext):
    user_data = session.get(message.from_user.id)
    if not user_data:
        await message.answer("/login to try")
        return

    if user_data['is_admin']:
        await message.answer("enter id to delete:")
        await state.set_state(ProductStateDelete.id)
    else:
        await message.answer("You are not admin")

@dp.message(ProductStateDelete.id)
async def get_id(message:types.Message,state:FSMContext):
    await state.update_data(id=message.text)
    data = await state.get_data()
    product = Products(id=data['id'])
    await product.delete()
    await message.answer('product deleted')
    await state.clear()

@dp.message(Command('getforuser'))
async def get(message:types.Message,state:FSMContext):
    try:
        if  session[message.from_user.id]:
            print('yes')
            data=Products.get_all()
            print('yes2')
            for i in data:
                key21=InlineKeyboardButton(text='add',callback_data=f'add_{i[0]}')
                keys12=InlineKeyboardMarkup(inline_keyboard=[[key21]])
                await message.answer(f'Product id: {i[0]} \n Product: {i[1]} \n Description: {i[2]}\n Price: {i[3]}$ \n Quantity: {i[4]}psc. \n Created at: {i[5]}',reply_markup=keys12)
    except Exception as ex:
        print(ex)
        await message.answer('/login to get')
        return

@dp.message(Command('showcart'))
async def get(message:types.Message,state:FSMContext):
    try:
        user_data = session.get(message.from_user.id)
        if user_data:
            data=Cart.get_all()
            for i in data:
                key12=InlineKeyboardButton(text='delete',callback_data=f'del_{i[0]}')
                keys13=InlineKeyboardMarkup(inline_keyboard=[[key12]])
                await message.answer(f'Product id: {i[0]} \n User id: {i[1]} \n Product_id: {i[2]}\n Quantity: {i[3]} \n Created at: {i[4]}',reply_markup=keys13)
        else:
            await message.answer("/login to try")
            return
    except:
        await message.answer("/login at first")  
        return


@dp.callback_query(F.data.startswith('add_'))
async def add_to_cart(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    product_id = int(callback.data.split('_')[1])
    if user_id not in cart:
        cart[user_id] = []

    cart[user_id].append(product_id)
    await callback.answer('Added to cart!')
    print(cart)
@dp.callback_query(F.data.startswith('del_'))
async def remove_from_cart(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    product_id = int(callback.data.split('_')[1])
    if user_id in cart and product_id in cart[user_id]:
        cart[user_id].remove(product_id)
        await callback.answer("deleted from cart")
    else:
        await callback.answer("not found")


@dp.message(Command("logout"))
async def logout(message: types.Message):
    user_id = message.from_user.id

    if user_id in session:
        session.pop(user_id)
        await message.answer("you are logout", reply_markup=keys)
    else:
        await message.answer("you are not login")
     


if __name__=='__main__':
    dp.run_polling(bot)    