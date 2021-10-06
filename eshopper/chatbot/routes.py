from flask import Flask, render_template, request, Blueprint

from eshopper.chatbot.chatbot import chatbot

chatbot1 = Blueprint('chatbot1', __name__)

@chatbot1.route("/chatbot")
def hom():
    return render_template("chatbot.html")


@chatbot1.route("/get")
def get_bot_response():
    userText = request.args.get('msg')
    return str(chatbot.get_response(userText))