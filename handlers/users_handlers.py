from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup
from aiogram.types import InlineKeyboardButton, CallbackQuery, InputMediaPhoto, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from database import is_registered_user, register_user, get_all_foods, get_food_with_id, save_order

user_router = Router()

class RegisterState(StatesGroup):
    full_name = State()
    phone = State()

@user_router.message(CommandStart())
async def handle_start(message: Message):
    user = is_registered_user(message.from_user.id)
    if user is None:
        start_text = (
            "<b>cb➡️ Assalomu alaykum!😄</b>\n"
            "<b>cb➡️ Botiga kush kelibsiz! 😄</b>\n\n"
            "Bu yerda siz:\n"
            "✅ Sevimli taomlaringizni tez va oson buyurtma qilishingiz,\n"
            "✅ Yetkazib berishni kuzatishingiz,\n"
            "✅ Hamyonbop narxlar bilan tanishishingiz mumkin! 😄\n\n"
            "Ro'yxatdan o'tish uchun quyidagi bir necha oddiy bosqichlarni bajaring. 📝\n"
            "Bu sizning buyurtmalaringizni <i>qulayroq</i> va <i>tezroq</i> qilishimizga yordam beradi.\n\n"
            "⬇️ <b>Keling, boshlaymiz!😉</b>"
        )



        register_button = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="👨‍💻👩‍💻 Ro'yxatdan o'tish")]
            ],
            resize_keyboard= True
        )
        

        await message.answer(text=start_text, reply_markup=register_button, parse_mode='HTML')
    else:
        main_keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🍟 Taomlar"), KeyboardButton(text="🚚 Buyurtmalar")],
                [KeyboardButton(text='💬 Bog\'lanish')]
            ],
            resize_keyboard=True
        )

        registration_text = (
            "✅ <b>Botimizga xush kelibsiz!</b>\n"
            "Endi siz <b>FoodOrder</b> botining barcha qulayliklaridan foydalanishiz mumkin! 😊\n"
            "❗ Quyidagi menyudan kerakli bo'limni tanlang:"
        )
        await message.answer(text=registration_text, reply_markup=main_keyboard, parse_mode='HTML')


@user_router.message(F.text == "👨‍💻👩‍💻 Ro'yxatdan o'tish")
async def start_register(message: Message, state: FSMContext):
    await state.set_state(RegisterState.full_name)
    text = name_request_text = (
        "📋 <b>Ro'yxatdan o'tishni boshlaymiz!</b>\n\n"
        "Iltimos, ismingizni kiriting:\n"
        "Masalan: <i>Ali</i> yoki <i>Shahnoza</i> 👇"
    )
    await message.answer(text=text, parse_mode='HTML')


@user_router.message(RegisterState.full_name)
async def get_full_name(message: Message, state: FSMContext):
    name = message.text
    await state.update_data(full_name=name) 
    await state.set_state(RegisterState.phone) 

    phone_text = (
        "📞 <b>Raqamingizni kiriting yoki yuboring:</b>\n\n"
        "Telefon raqamingizni quyidagi formatda kiriting:\n"
        "<i>+998991234567</i>\n\n"
        "Yoki qulaylik uchun pastdagi <b>📲 Raqamni yuborish</b> tugmasidan foydalaning."
    )
    phone_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📲 Raqamni yuborish", request_contact=True)]
        ],
        resize_keyboard=True,
    )
    await message.answer(text=phone_text, reply_markup=phone_keyboard, parse_mode='HTML')


@user_router.message(F.text == "👨‍💻👩‍💻 Ro'yxatdan o'tish")
async def start_register(message: Message, state: FSMContext):
    await state.set_state(RegisterState.full_name)
    text = name_request_text = (
        "📋 <b>Ro'yxatdan o'tishni boshlaymiz!</b>\n\n"
        "Iltimos, ismingizni kiriting:\n"
        "Masalan: <i>Ali</i> yoki <i>Shahnoza</i> 👇"
    )
    await message.answer(text=text, parse_mode='HTML')


@user_router.message(RegisterState.phone)
async def get_phone(message: Message, state: FSMContext):
    if message.contact:
        phone_n = message.contact.phone_number
    else:
        phone_n = message.text

    data = await state.get_data()
    name = data['full_name']
    chat_id = message.from_user.id

    register_user(chat_id, name, phone_n)

    main_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🍟 Taomlar"), KeyboardButton(text="🚚 Buyurtmalar")],
            [KeyboardButton(text='💬 Bog\'lanish')]
        ],
        resize_keyboard=True
    )

    registration_text = (
        "✅ <b>Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!</b>\n"
        "Endi siz <b>FoodOrder</b> botining barcha qulayliklaridan foydalanishiz mumkin! 😊\n"
        "❗ Quyidagi menyudan kerakli bo'limni tanlang:"
    )
    await message.answer(text=registration_text, reply_markup=main_keyboard, parse_mode='HTML')
    await state.clear()


@user_router.message(F.text == '💬 Bog\'lanish')
async def contact(message: Message):
    support_text = (
        "📞 <b>Qo'llab-quvvatlash xizmati</b>\n"
        "Agar sizda savollar, muammolar yoki takliflar bo'lsa — biz bilan bog'lanishingiz mumkin.\n"
        "💬 <b>Telegram:</b> <a href='https://t.me/not_mason'>admin</a>\n"
        "📧 <b>Email:</b> zeronoobx77@gmail.ru\n"
        "⏰ Ish vaqti: Har kuni 09:00 - 22:00\n"
        "Sizga yordam berishdan mamnunmiz! 😊" 
    )
    await message.answer(text=support_text, parse_mode='HTML', disable_web_page_preview=True)


@user_router.message(F.text == '🍟 Taomlar')
async def get_foods(message: Message):
    text = "Quyidagi taomlardan birini tanlang:"

    keyboard_list = []
    foods = get_all_foods()
    if foods is not None:
        for food in foods:
            keyboard_list.append([InlineKeyboardButton(text=food[1], callback_data=f"food_{food[0]}")])

    food_keyboards = InlineKeyboardMarkup(
        inline_keyboard=keyboard_list
    )

    await message.answer_photo(photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQLDv5iPzx8vyqqelI1QMB1Yzew9nWggcz8wg&s", caption=text, reply_markup=food_keyboards)
     

@user_router.callback_query(F.data.startswith("food_"))
async def choise_food(callback_query: CallbackQuery):
    data = callback_query.data.split("_")
    food_id = data[1]
    food = get_food_with_id(food_id)
    print(food)

    food_text = (
        f"🍗 <b>Taom:</b> {food[1]}\n"
        f"💰 <b>Narx:</b> {food[3]} $\n"
        f"✅ <i>{food[4]}!</i>\n"
        f"Taom miqdorini pastdagi tugmalar orqali belgilang 😊"
    )

    quantity = 1

    keyboards = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='➖', callback_data=f"decrease_{quantity}_{food_id}"),
                InlineKeyboardButton(text=str(quantity), callback_data=f"nothing{quantity}_{food_id}"),
                InlineKeyboardButton(text='➕', callback_data=f"increase_{quantity}_{food_id}")
            ],
            [
                InlineKeyboardButton(text='⬅️ orqaga', callback_data=f"cancel_foods_{food_id}"),
                InlineKeyboardButton(text="➡️ davom etish", callback_data=f"quantity_{food_id}_{quantity}")
            ]
        ]
    )

    await callback_query.message.edit_media(media=InputMediaPhoto(media=FSInputFile(food[2]), caption=food_text, parse_mode='HTML'), reply_markup=keyboards)


@user_router.callback_query(F.data.startswith("decrease"))
async def decrease_quantity(callback_query: CallbackQuery):
    data = callback_query.data.split("_")
    quantity = int(data[1])
    food_id = data[2]

    if quantity > 1:
        quantity-=1

        keyboards = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text='➖', callback_data=f"decrease_{quantity}_{food_id}"),
                    InlineKeyboardButton(text=str(quantity), callback_data=f"nothing{quantity}_{food_id}"),
                    InlineKeyboardButton(text='➕', callback_data=f"increase_{quantity}_{food_id}")
                ],
                [
                    InlineKeyboardButton(text='⬅️ orqaga', callback_data=f"cancel_foods_{food_id}"),
                    InlineKeyboardButton(text="➡️ davom etish", callback_data=f"quantity_{food_id}_{quantity}")
                ]
            ]
        )

        await callback_query.message.edit_reply_markup(reply_markup=keyboards)
    else:
        await callback_query.answer(text="Taom soni 1ta dan kam bo'lishi mumkin emas.")


@user_router.callback_query(F.data.startswith("increase"))
async def increase_quantity(callback_query: CallbackQuery):


    data = callback_query.data.split("_")
    quantity = int(data[1])
    food_id = data[2]  

    if quantity < 10:
        quantity += 1

        keyboards = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text='➖', callback_data=f"decrease_{quantity}_{food_id}"),
                    InlineKeyboardButton(text=str(quantity), callback_data=f"nothing{quantity}_{food_id}"),
                    InlineKeyboardButton(text='➕', callback_data=f"increase_{quantity}_{food_id}")
                ],
                [
                    InlineKeyboardButton(text='⬅️ orqaga', callback_data=f"cancel_foods_{food_id}"),
                    InlineKeyboardButton(text="➡️ davom etish", callback_data=f"quantity_{food_id}_{quantity}")
                ]
            ]
        )

        await callback_query.message.edit_reply_markup(reply_markup=keyboards)
    else:
        await callback_query.answer(text="Taom soni 10ta dan oshishi mumkin emas.")


@user_router.callback_query(F.data.startswith("cancel_foods_"))
async def cancel_foods(callback_query: CallbackQuery):
    text = "Quyidagi taomlardan birini tanlang:"

    keyboard_list = []
    foods = get_all_foods()
    if foods is not None:
        for food in foods:
            keyboard_list.append([InlineKeyboardButton(text=food[1], callback_data=f"food_{food[0]}")])

    food_keyboards = InlineKeyboardMarkup(
        inline_keyboard=keyboard_list
    )

    await callback_query.message.edit_media(media=InputMediaPhoto(media="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQLDv5iPzx8vyqqelI1QMB1Yzew9nWggcz8wg&s", caption=text), reply_markup=food_keyboards)

class LocationState(StatesGroup):
    location = State()

@user_router.callback_query(F.data.startswith("quantity_"))
async def ask_location(callback_query: CallbackQuery, state: FSMContext):
    data = callback_query.data.split("_")

    food_id = data[1] 
    quantity = data[2] 

    await state.set_state(LocationState.location)
    await state.update_data(food_id=food_id, quantity=quantity)

    text = "Buyurtma manzilini yuboring. "
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📍 Locatsiya yuborish", request_location=True)]
        ],
        resize_keyboard=True
    )
    await callback_query.message.delete()
    await callback_query.message.answer(text=text, reply_markup=keyboard)


@user_router.message(LocationState.location)
async def get_location(message: Message, state: FSMContext):
    location = message.location
    lat = location.latitude
    long = location.longitude

    data = await state.get_data()
    food_id = data['food_id']
    quantity = data['quantity']

    food = get_food_with_id(food_id=food_id)

    gmap_url = f"https://www.google.com/maps?q={lat},{long}"

    text = (
        "✅ <b>Buyurtma ma'lumotlari</b>\n"
        f"🍗 <b>Taom:</b> {food[1]}\n"
        f"📦 <b>Soni:</b> {quantity} ta\n"
        f"📍 <b>Manzil:</b> <a href='{gmap_url}'>Google xaritada ko'rish</a>\n"
        "✅ Tasdiqlash uchun pastdagi tasdiqlash tugmasini bosing yoki bekor qiling."
    )

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cencel_order"),
                InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"order_accept_{food_id}_{quantity}_{lat}_{long}")
            ]
        ]
    )
    
    await state.clear()
    await message.answer(text=text, reply_markup=keyboard, parse_mode='HTML', disable_web_page_preview=True)

@user_router.callback_query(F.data.startswith('cencel_order'))
async def cancel_order(callback_query: CallbackQuery):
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
    await callback_query.message.delete()
    await callback_query.message.answer(text=text, reply_markup=main_keyboard, parse_mode='HTML')


@user_router.callback_query(F.data.startswith('order_accept_'))
async def order_accept(callback: CallbackQuery):
    data = callback.data.split("_")
    food_id = data[2]
    quantity = data[3]
    lat = data[4]
    long = data[5]
    user = is_registered_user(callback.from_user.id)

    save_order((food_id), (user[0]), (quantity), lat, long)

    main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍟 Taomlar"), KeyboardButton(text="🚚 Buyurtmalar")],
        [KeyboardButton(text='💬 Bog\'lanish')]
    ],
    resize_keyboard=True
)

    text = (
        "<b>✅ Buyurtma muvaffaqqiyatli yaratildi. Tez orada siz bilan bog'lanishadi</b>\n"
        "❗ Quyidagi menyudan kerakli bo'limni tanlang:"
    )
    await callback.message.delete()
    await callback.message.answer(text=text, reply_markup=main_keyboard, parse_mode='HTML')
