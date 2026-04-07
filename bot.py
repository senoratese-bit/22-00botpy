import json
import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

BOT_TOKEN = "8442204653:AAHwUFaMToLVyuaUIxoQn8vd64kyCUVZytg"
ADMIN_ID = 6706047006  # ваш Telegram ID

# Хранилище балансов (в памяти)
balances = {}

async def handle(update: Update, context):
    data = json.loads(update.effective_message.web_app_data.data)
    
    if data.get('type') == 'admin_deposit':
        # Проверяем, что запрос от администратора
        if update.effective_user.id != ADMIN_ID:
            return
        
        user_id = str(data.get('targetId'))
        amount = int(data.get('amount'))
        
        # Сохраняем баланс
        balances[user_id] = balances.get(user_id, 0) + amount
        
        # Подтверждение администратору
        await update.message.reply_text(f"✅ Пользователю {user_id} начислено {amount} ₽")
        
        # Уведомление пользователю
        try:
            await context.bot.send_message(
                chat_id=user_id,
                text=f"🎉 Ваш баланс пополнен на {amount} ₽!"
            )
        except Exception as e:
            print(f"Не удалось отправить сообщение пользователю {user_id}: {e}")

# Запуск бота
app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle))
print("Бот запущен и готов к работе!")
app.run_polling()
