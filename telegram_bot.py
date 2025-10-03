#!/usr/bin/env python3
"""
Telegram Bot for Intelligent Content Generation
Interactive book generation through Telegram (python-telegram-bot v12.8)
"""

import os
import time
import logging
from telegram import (
    Update, ReplyKeyboardMarkup, ReplyKeyboardRemove,
    InputFile
)
from telegram.ext import (
    Updater, CommandHandler, MessageHandler, Filters,
    ConversationHandler, CallbackContext
)

from content_strategy import get_content_strategy
from metadata_analyzer import metadata_analyzer
from docx_generator import docx_generator
import user_manager

# ---------------- Bot Token ----------------
BOT_TOKEN = "8331907931:AAE_jY2W0dXSnwgPNYo1l2KRhS1tbtQjY-k"

# ---------------- Logging ----------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ---------------- Conversation states ----------------
TITLE, DESCRIPTION, CATEGORY, NICHE, CONFIRM = range(5)


# ---------------- Persistent Menu ----------------
def main_menu_keyboard():
    return ReplyKeyboardMarkup(
        [
            ["📚 Start Book", "💰 Balance"],
            ["💳 Subscribe", "ℹ️ Help"]
        ],
        resize_keyboard=True
    )


class TelegramBookBot:
    # ---------------- Menu & Conversation ----------------
    def start(self, update: Update, context: CallbackContext):
        """Show welcome message + persistent menu."""
        user = update.message.from_user
        user_manager.create_user(user.id, user.username or user.first_name)
        user_data = user_manager.get_user(user.id)

        update.message.reply_text(
            f"👋 Welcome {user.first_name}!\n\n"
            f"📚 This is the *Intelligent Book Generator Bot*.\n"
            f"💰 Your current token balance: {user_data['token_balance']}\n\n"
            "Use the menu below to get started ⬇️",
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard()
        )

    def start_book_flow(self, update: Update, context: CallbackContext) -> int:
        """Entry point for the book generation flow."""
        context.user_data.clear()   # 👈 reset only this user’s state
        update.message.reply_text(
            "📚 Let's create your book!\n\n"
            "Please send me the *title* of your book:",
            parse_mode="Markdown",
            reply_markup=ReplyKeyboardRemove()
        )
        return TITLE

    def get_title(self, update: Update, context: CallbackContext) -> int:
        context.user_data["title"] = update.message.text
        update.message.reply_text(
            f"✅ Title saved: {update.message.text}\n\nNow send me a brief description:"
        )
        return DESCRIPTION

    def get_description(self, update: Update, context: CallbackContext) -> int:
        context.user_data["description"] = update.message.text

        analysis = metadata_analyzer.analyze_metadata(
            context.user_data["title"], context.user_data["description"]
        )
        context.user_data["suggested_category"] = analysis["category"]
        context.user_data["suggested_niche"] = analysis["niche"]

        reply_keyboard = [["Fiction", "Non-Fiction", "Children"]]
        update.message.reply_text(
            f"✅ Description saved!\n\n"
            f"Suggested: {analysis['category'].title()} → {analysis['niche'].replace('_',' ').title()}\n\n"
            "Please choose the main category:",
            reply_markup=ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True),
        )
        return CATEGORY

    def get_category(self, update: Update, context: CallbackContext) -> int:
        category = update.message.text.lower()
        context.user_data["category"] = category

        if category == "fiction":
            niches = ["Fantasy", "Romance", "Mystery", "Science Fiction", "Horror", "General"]
        elif category == "non-fiction":
            niches = ["Self-Help", "Educational", "Cookbook", "Business", "Health & Fitness", "General"]
        else:
            niches = ["Picture Books", "Educational", "Young Adult", "General"]

        reply_keyboard = [niches[i: i + 2] for i in range(0, len(niches), 2)]
        update.message.reply_text(
            f"✅ Category: {category.title()}\n\nNow choose the specific niche:",
            reply_markup=ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True),
        )
        return NICHE

    def get_niche(self, update: Update, context: CallbackContext) -> int:
        niche = update.message.text.lower().replace(" ", "_").replace("&", "and")
        context.user_data["niche"] = niche

        strategy = get_content_strategy(context.user_data["category"], niche)
        update.message.reply_text(
            f"📖 Book Details:\n"
            f"Title: {context.user_data['title']}\n"
            f"Description: {context.user_data['description']}\n"
            f"Category: {context.user_data['category'].title()}\n"
            f"Niche: {niche.replace('_',' ').title()}\n\n"
            f"Content Strategy: {strategy['template'][:100]}...\n\n"
            "Generate this book?",
            reply_markup=ReplyKeyboardMarkup([["Yes", "No"]], one_time_keyboard=True, resize_keyboard=True),
        )
        return CONFIRM

    def confirm_generation(self, update: Update, context: CallbackContext) -> int:
        user_choice = update.message.text.lower()
        user = update.message.from_user

        if not user_manager.has_sufficient_tokens(user.id):
            update.message.reply_text("⚠️ Not enough tokens. Use 💳 Subscribe.", reply_markup=main_menu_keyboard())
            return ConversationHandler.END

        if user_choice == "yes":
            update.message.reply_text("🚀 Generating your book... please wait.")
            docx_path = docx_generator.generate_from_metadata(
                context.user_data["title"], context.user_data["description"],
                context.user_data["category"], context.user_data["niche"]
            )
            user_manager.update_tokens(user.id, -100)
            self._send_docx_file(update, context, docx_path, "✅ Your book is ready!")
            update.message.reply_text("📖 Done! Use 📚 Start Book to create another.", reply_markup=main_menu_keyboard())
        else:
            update.message.reply_text("❌ Cancelled.", reply_markup=main_menu_keyboard())

        return ConversationHandler.END

    # ---------------- Menu Actions ----------------
    def subscribe(self, update, context):
        user = update.message.from_user
        link = f"https://maroon-fox-375171.hostingersite.com/index.php?telegram_id={user.id}&username={user.username or user.first_name}"
        update.message.reply_text(
            f"💳 Pay ₦10,000 here:\n\n🔗 [Payment Link]({link})",
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard()
        )

    def balance(self, update, context):
        user = update.message.from_user
        data = user_manager.get_user(user.id)
        if data:
            update.message.reply_text(
                f"💰 Tokens: {data['token_balance']}\n"
                f"📌 Subscription: {data['subscription_status'].title()}",
                reply_markup=main_menu_keyboard()
            )
        else:
            update.message.reply_text("⚠️ You are not registered yet. Use 📚 Start Book.", reply_markup=main_menu_keyboard())

    def help(self, update, context):
        update.message.reply_text(
            "🤖 *Bot Menu*\n\n"
            "📚 Start Book – Begin book creation\n"
            "💰 Balance – Check tokens\n"
            "💳 Subscribe – Buy tokens\n"
            "ℹ️ Help – Show this menu",
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard()
        )

    # ---------------- Utilities ----------------
    def _send_docx_file(self, update: Update, context: CallbackContext, path: str, caption: str):
        try:
            with open(path, "rb") as f:
                update.message.reply_document(
                    document=InputFile(f, filename=os.path.basename(path)),
                    caption=caption,
                    timeout=180,
                )
        except Exception as e:
            logger.error("Error sending file: %s", e)
            update.message.reply_text("❌ Error sending file.", reply_markup=main_menu_keyboard())


# ---------------- Main ----------------
def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    bot = TelegramBookBot()

    # Conversation for book flow
    conv_handler = ConversationHandler(
        entry_points=[MessageHandler(Filters.regex("^📚 Start Book$"), bot.start_book_flow)],
        states={
            TITLE: [MessageHandler(Filters.text & ~Filters.command, bot.get_title)],
            DESCRIPTION: [MessageHandler(Filters.text & ~Filters.command, bot.get_description)],
            CATEGORY: [MessageHandler(Filters.text & ~Filters.command, bot.get_category)],
            NICHE: [MessageHandler(Filters.text & ~Filters.command, bot.get_niche)],
            CONFIRM: [MessageHandler(Filters.text & ~Filters.command, bot.confirm_generation)],
        },
        fallbacks=[CommandHandler("cancel", bot.help)],
        allow_reentry=True,
    )
    dp.add_handler(conv_handler)

    # Menu handlers
    dp.add_handler(CommandHandler("start", bot.start))  # show menu
    dp.add_handler(MessageHandler(Filters.regex("^💰 Balance$"), bot.balance))
    dp.add_handler(MessageHandler(Filters.regex("^💳 Subscribe$"), bot.subscribe))
    dp.add_handler(MessageHandler(Filters.regex("^ℹ️ Help$"), bot.help))

    print("🤖 Telegram Bot running with persistent menu...")
    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
