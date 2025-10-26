import psycopg2
import asyncio
import aiogram
from aiogram import Bot ,Dispatcher ,types,F
from aiogram.filters import Command
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup


bot=Bot(token='8315762140:AAGNa-1mLsBeDpvIyDetZOX8XHDALwduAYI')
dp=Dispatcher()


key1 = KeyboardButton(text='/register')
key2 = KeyboardButton(text='/login')


key3=KeyboardButton(text='/add')
key4=KeyboardButton(text='/get')
key5=KeyboardButton(text='/update')
key6=KeyboardButton(text='/delete')
key7=KeyboardButton(text='/logout')

key8=KeyboardButton(text='/addtocart')
key9=KeyboardButton(text='/showcart')
key10=KeyboardButton(text='/getforuser')

keys = ReplyKeyboardMarkup(keyboard=[[key1, key2]], resize_keyboard=True)
keys2 =ReplyKeyboardMarkup(keyboard=[[key3, key4],[key5, key6],[key7]], resize_keyboard=True)
keys3 = ReplyKeyboardMarkup(keyboard=[[key9],[key10]], resize_keyboard=True)


class Register(StatesGroup):
    username=State()
    fullname=State()
    password=State()

class Login(StatesGroup):
    username=State()
    password=State()    


class ProductState(StatesGroup):
    name = State()
    description = State()
    price = State()
    quantity = State() 

class ProductStateUpdate(StatesGroup):
    id = State()
    name = State()
    description = State()
    price = State()
    quantity = State()
    created_at = State()

class ProductStateDelete(StatesGroup):
    id = State()
    name = State()
    description = State()
    price = State()
    quantity = State()
    created_at = State()


class AddProductToCart(StatesGroup):
    name = State()
    description = State()
    price = State()
    quantity = State()
    date = State()

