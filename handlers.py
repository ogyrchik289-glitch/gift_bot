from aiogram import Router
from aiogram.filters import Command
from aiogram import F
from aiogram.types import Message, FSInputFile
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext  
from aiogram.filters import StateFilter
import asyncio


router = Router()

class Registration(StatesGroup):
    waiting_for_name = State()
    waiting_for_age = State()
    waiting_for_hobby = State()
    

@router.message(Command("start"))
async def  start_command(message: Message, state: FSMContext):
    await message.answer("Привет я бот для высчитывания продуктивности")
    await state.set_state(Registration.waiting_for_name)
    await message.answer("Как тебя зовут?")
    
@router.message(StateFilter(Registration.waiting_for_name))
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Registration.waiting_for_age)
    await message.answer("Теперь скажи сколько тебе лет?")
    
@router.message(StateFilter(Registration.waiting_for_age))
async def get_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Пожалуйста введите число")
        return
    await state.update_data(age=message.text)
    await state.set_state(Registration.waiting_for_hobby)
    await message.answer("Отлично! Теперь скажи чем ты в основном занимаешься? В каком деле ты хочешь измерить свою продуктивность")
    
@router.message(StateFilter(Registration.waiting_for_hobby))
async def get_hobby(message: Message, state: FSMContext):
    await state.update_data(hobby=message.text)
    
    data = await state.get_data()
    
    name = data["name"]
    age = int(data["age"])
    hobby = data["hobby"]
    
    await state.clear()
    await message.answer("Регистрация завершена")
    await asyncio.sleep(3)

    await message.answer("Начинаю высчитывать продуктивность... Осталось 7 секнуд...")
    await asyncio.sleep(7)
    await message.answer("Готво")
    await message.answer(f"Имя: {name} | Возарст: {age} | Хобби: {hobby}")
    its_you = FSInputFile("pics/pic6.jpg")
    await message.answer_photo(photo=its_you, caption="Вот результат!")
    proud_of = FSInputFile("pics/pic2.jpg")
    await message.answer_photo(photo=proud_of, caption="Я правда тобой горжусь, ты много стараешься))")
    await asyncio.sleep(3)
    await message.answer("Внимание... Новая обработка информации...")
    await asyncio.sleep(5)
    await message.answer(""" Рузана, я хотел тебе сказать что ты хороший человек, а ешё ты иногда бываешь очень милой. 
                    Мне комфортно проводить с тобой вермя, мне очень нравится когда ты меня слушаешь, пытаешься поддержать и помочь.
                    Я тобой очень дорожу, и хочу сказать тебе, что ты стала для меня особенным человком за небольшой период времени
                    Не буду ходить вокруг да около, ты мне нравишься, уже не так как я говорил до этого, теперь ты мне нравишься и как девушка тоже
                    Я лишь хотел сказать тебе это, чтоб ты знала, т.к на взаимность рассчитывать смысла мало""")
    pic = FSInputFile("pics/pic1.jpg")
    await message.answer_photo(photo=pic)
            
    
    
    
    
