from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ConversationHandler, CommandHandler, MessageHandler, Filters, CallbackContext
import requests

# States
NAME, AGE, LOCATION, EDUCATION, SKILLS = range(5)

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Welcome! Let's set up your profile.\nWhat is your full name?")
    return NAME

def get_name(update: Update, context: CallbackContext):
    context.user_data['name'] = update.message.text
    update.message.reply_text("Great. How old are you?")
    return AGE

def get_age(update: Update, context: CallbackContext):
    context.user_data['age'] = update.message.text
    update.message.reply_text("Where are you located?")
    return LOCATION

def get_location(update: Update, context: CallbackContext):
    context.user_data['location'] = update.message.text
    update.message.reply_text("What is your highest education level?")
    return EDUCATION

def get_education(update: Update, context: CallbackContext):
    context.user_data['education'] = update.message.text
    update.message.reply_text("List some of your skills:")
    return SKILLS

def get_skills(update: Update, context: CallbackContext):
    context.user_data['skills'] = update.message.text

    # Send data to Django backend API
    payload = {
        "name": context.user_data['name'],
        "age": context.user_data['age'],
        "location": context.user_data['location'],
        "education": context.user_data['education'],
        "skills": context.user_data['skills'],
    }
    requests.post("http://localhost:8000/api/users/", json=payload)

    update.message.reply_text("Profile saved! You can now generate resumes and apply for jobs.")
    return ConversationHandler.END

def cancel(update: Update, context: CallbackContext):
    update.message.reply_text("Onboarding cancelled.")
    return ConversationHandler.END

onboarding_handler = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        NAME: [MessageHandler(Filters.text & ~Filters.command, get_name)],
        AGE: [MessageHandler(Filters.text & ~Filters.command, get_age)],
        LOCATION: [MessageHandler(Filters.text & ~Filters.command, get_location)],
        EDUCATION: [MessageHandler(Filters.text & ~Filters.command, get_education)],
        SKILLS: [MessageHandler(Filters.text & ~Filters.command, get_skills)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)
