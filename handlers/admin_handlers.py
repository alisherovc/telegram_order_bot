from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database import is_admin_user, create_food, get_all_foods, delete_food

admin_router = Router()

@admin_router.message(Command('admin'))
async def handle_admin(message: Message):
    chat_id = message.from_user.id
    if is_admin_user(chat_id):
        

        text = (
            "<b>Admin panelga xush kelibsiz!</b>\n\n"
            "Bu yerda siz foydalanuvchilarni boshqarishingiz, statistikani ko'rishingiz "
            "va tizim sozlamalarini o'zgartirishingiz mumkin.\n\n"
            "<i>Ishingizga omad tilaymiz!</i>"
        )
        admin_keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Taomlar"), KeyboardButton(text="Buyurtmalarim")],
                [KeyboardButton(text="Foydalanuvchilar"), KeyboardButton(text="◀️ Chiqish")]
            ],
            resize_keyboard=True
        )

        await message.answer(text=text, reply_markup=admin_keyboard, parse_mode='HTML')
    else:
        await message.answer('Siz admin emassiz!') 


@admin_router.message(F.text == "◀️ Chiqish")
async def close_admin_panel(message: Message):
    chat_id = message.from_user.id
    if not  is_admin_user(chat_id):
        return

    main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
            [KeyboardButton(text="🍟 Taomlar"), KeyboardButton(text="🚚 Buyurtmalar")],
            [KeyboardButton(text='💬 Bog\'lanish')]
        ],
        resize_keyboard=True
    )

    text = (
        "✅ <b>Xush kelibsiz!</b>\n"
        "Endi siz <b>FoodOrder</b> botining barcha qulayliklaridan foydalanishiz mumkin! 😊\n"
        "❗ Quyidagi menyudan kerakli bo'limni tanlang:"
    ) 

    await message.answer(text=text, reply_markup=main_keyboard, parse_mode='HTML')
     

@admin_router.message(F.text == "Taomlar")
async def food_managemant(message: Message):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return
    
    text = (
        "<b>🍽️ Taomlar bo'limi</b>\n\n"
        "Bu yerda siz taomlarni ko'rishingiz, qo'shishingiz yoki o'chirishingiz mumkin.\n\n"
        "👇 <i>Kerakli tugmani tanlang:</i>"
    )
    keyboard = ReplyKeyboardMarkup(
    keyboard=[
            [
                KeyboardButton(text="📋 All foods"),
                KeyboardButton(text="➕ Add food")
            ],
            [
                KeyboardButton(text="❌ Delete food"),
                KeyboardButton(text="◀️ Close")
            ]
        ],
        resize_keyboard=True
    )
    
    await message.answer(text=text, reply_markup=keyboard, parse_mode='HTML')


class AddFoodStatesGroup(StatesGroup):
    name = State()
    image = State()
    price = State()
    description = State()


# Taomlar bo'limi
@admin_router.message(F.text == "➕ Add food")
async def add_food(message: Message, state: FSMContext):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return 
    
    await state.set_state(AddFoodStatesGroup.name)

    await message.answer("Food nomini kiriting: ") 

@admin_router.message(AddFoodStatesGroup.name)
async def get_food_name(message: Message, state: FSMContext):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return
    
    name = message.text 

    await state.update_data(name=name)

    await state.set_state(AddFoodStatesGroup.image)

    await message.answer("Food rasmini yuboring. ")  


@admin_router.message(AddFoodStatesGroup.image) 
async def get_food_image(message: Message, state: FSMContext):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return
    try:
        photo = message.photo[-1]
        file = await message.bot.get_file(photo.file_id)
        
        image_path = f"images/{photo.file_id}.jpg"

        await message.bot.download_file(file_path=file.file_path, destination=image_path)
        await state.update_data(image_path=image_path)
        await state.set_state(AddFoodStatesGroup.price)

        await message.answer("Endi foodni narxini kiriting ($): ")

    except Exception as e:
        await message.answer(f"Rasm yuborishda xatolik bor {e}")

    
@admin_router.message(AddFoodStatesGroup.price)
async def get_food_price(message: Message, state: FSMContext):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return
    try:
        price = message.text 
        await state.update_data(price=price)
    except Exception as e:
        await message.answer(f"Price float tipida bo'lishi kerak: {e}")
        return
    

    await state.set_state(AddFoodStatesGroup.description)

    await message.answer("Food description yuboring. ")


@admin_router.message(AddFoodStatesGroup.description)
async def get_food_description(message: Message, state: FSMContext):
    chat_id = message.from_user.id

    if not is_admin_user(chat_id):
        return
    data = await state.get_data()
    description = message.text

    create_food(data['name'], data['image_path'], data['price'], description)

    await message.answer('Food muvoffaqqiyatli qo\'shildi.')

    await state.clear() 


@admin_router.message(F.text == '📋 All foods')
async def get_all_foods_menu(message: Message):
    foods = get_all_foods()
    text_lines = ["@ <b>Taomlar ro'yxati</b>\n"]
    for food in foods:
        _, name, _, price, desc = food
        text_lines.append(
            f" @ <b>{name}</b> \n  Narxi: {price}$ \n  Tavsif: {desc} \n"
        )

    text = "\n".join(text_lines)
    await message.answer(text, parse_mode="HTML") 


class DeleteFoodStates(StatesGroup):
    food_id = State()


@admin_router.message(F.text == '❌ Delete food')
async def get_foodid_for_delete(message: Message, state: FSMContext):
    await state.set_state(DeleteFoodStates.food_id)
    await message.answer("Ochirildigan foodni idisini kiriting: ")


@admin_router.message(DeleteFoodStates.food_id)
async def delete_food(message: Message, state: FSMContext):
    try:    
        food_id = int(message.text)
        resp = delete_food(food_id)
        if not resp:
            await message.answer(f"bazada {food_id} ga teng food mavjud emas")
            return
        
        await message.answer("Food o'chirildi.")
    except Exception as e:
        await message.answer(f"Qandaydir xatolik yuz berdi: {e}")


