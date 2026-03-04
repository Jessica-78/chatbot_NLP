import re
import nltk
import spacy
from nltk.tokenize import word_tokenize

nlp = spacy.load("en_core_web_sm")


awaiting_wellbeing_reply = False


def clean_text(text: str) -> str:
    return re.sub(r"[^\w\s]", "", text.lower().strip())


def get_response(user_input: str) -> str:
    global awaiting_wellbeing_reply

    text = clean_text(user_input)

    if any(word in text for word in [
        "hi", "hello", "hey", "good morning", "good evening", "good day"
    ]):
        return "Hello! How can I help you?"

    if any(phrase in text for phrase in [
        "who are you",
        "what are you",
        "tell me about yourself",
        "your name",
        "your purpose"
    ]):
        return "I am a rule-based NLP chatbot designed to answer basic questions."

    if any(phrase in text for phrase in [
        "how are you",
        "how are you doing",
        "how is it going"
    ]):
        awaiting_wellbeing_reply = True
        return "I'm doing well, Thank you. How about you?"

    if awaiting_wellbeing_reply and any(phrase in text for phrase in [
        "good",
        "fine",
        "great",
        "not bad",
        "doing well",
        "doing good",
        "i am good",
        "i am fine",
        "im good",
        "im fine"
    ]):
        awaiting_wellbeing_reply = False
        return "Glad to hear that! How can I help you today?"

    # ---------- WELL-BEING NEGATIVE ----------
    if awaiting_wellbeing_reply and any(phrase in text for phrase in [
        "bad",
        "not good",
        "not fine",
        "sad",
        "tired",
        "feeling low",
        "i am bad",
        "i am not good",
        "im bad",
        "im not good"
    ]):
        awaiting_wellbeing_reply = False
        return "I'm sorry to hear that 😔 Want to tell me what’s going on?"

    # ---------- DOMAIN KNOWLEDGE (IMPORTANT: BEFORE FALLBACK) ----------
    if "iot" in text or "internet of things" in text:
        return (
            "IoT stands for Internet of Things. "
            "It refers to physical devices connected to the internet that "
            "collect and share data, like smart lights, sensors, and wearables."
        )

    if "robot" in text or "robotics" in text:
        return (
            "Robotics is a field of engineering and science that focuses on "
            "designing, building, and controlling robots."
        )

    # ---------- HELP ----------
    if any(word in text for word in [
        "help", "assist", "support", "guide"
    ]):
        return "I can help with greetings, chatbot info, IoT, Robotics, and simple questions."

    # ---------- THANK YOU ----------
    if any(word in text for word in [
        "thank", "thanks", "thank you"
    ]):
        return "You're welcome! 😊"

    # ---------- GOODBYE ----------
    if any(word in text for word in [
        "bye", "goodbye", "exit", "quit"
    ]):
        return "Goodbye! Have a nice day 👋"

    # ---------- SPACY (NAME QUESTION) ----------
    doc = nlp(text)
    for token in doc:
        if token.lemma_ == "name":
            return "I am a hybrid NLP rule-based chatbot."

    # ---------- FALLBACK ----------
    return (
        "I can help with:\n\n"
        " Greetings (hi, hello),   Chatbot information,  Basic topics like IoT and Robotics,  Simple help questions\n\n"
        "Try asking something related 😊"
    )
