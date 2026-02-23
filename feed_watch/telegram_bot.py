import os
import telebot

class Bot:
    def __init__(self):
        self.bot = telebot.TeleBot(os.environ.get("BOT_TOKEN"))
        self.chat_id = os.environ.get("BOT_CHAT_ID")

    def send_alert(self, s):
        self.bot.send_message(
            self.chat_id,
            s
        )