import os
import time
import getpass

print("=== AI-to-AI Chat ===")
print("Sprache / Language:")
print("1 - Deutsch")
print("2 - English")
lang = input("\nWahl / Choice (1 oder 2): ").strip()

if lang == "2":
    texte = {
        "api_title": "\nChoose your API:\n1 - Google Gemini (gemini-3.5-flash-lite)\n2 - OpenAI (gpt-4o-mini)",
        "api_prompt": "\nYour choice (1 or 2): ",
        "key_prompt": "Enter API key: ",
        "start": "\nStarting with {model} (Press Ctrl + C to stop)...\n",
        "init_msg": "Hello! How can I help you today?",
        "ai1": "AI 1",
        "ai2": "AI 2",
        "no_reply": "[There was no response]",
        "invalid": "Invalid choice. Please restart the script."
    }
else:
    texte = {
        "api_title": "\nWähle deine API:\n1 - Google Gemini (gemini-3.5-flash-lite)\n2 - OpenAI (gpt-4o-mini)",
        "api_prompt": "\nDeine Wahl (1 oder 2): ",
        "key_prompt": "API-Key eingeben: ",
        "start": "\nStarte mit {model} (Abbruch mit Strg + C)...\n",
        "init_msg": "Hallo! Wie kann ich dir heute helfen?",
        "ai1": "KI 1",
        "ai2": "KI 2",
        "no_reply": "[Es hat keine Antwort gegeben]",
        "invalid": "Ungültige Auswahl. Bitte starte das Skript neu."
    }

print(texte["api_title"])
wahl = input(texte["api_prompt"]).strip()

nachricht = texte["init_msg"]

def bereinige_text(roh_text):
    if not roh_text or not roh_text.strip():
        return texte["no_reply"]
    return roh_text.strip()

if wahl == "1":
    from google import genai
    
    api_key = os.environ.get("GEMINI_API_KEY") or getpass.getpass(texte["key_prompt"])
    client = genai.Client(api_key=api_key)
    MODEL = "gemini-3.5-flash-lite"

    chat_1 = client.chats.create(model=MODEL)
    chat_2 = client.chats.create(model=MODEL)

    print(texte["start"].format(model=MODEL))
    print(f"{texte['ai1']}: {nachricht}\n")

    while True:
        antwort_2 = bereinige_text(chat_2.send_message(nachricht).text)
        print(f"{texte['ai2']}: {antwort_2}\n")
        time.sleep(2)

        nachricht = bereinige_text(chat_1.send_message(antwort_2).text)
        print(f"{texte['ai1']}: {nachricht}\n")
        time.sleep(2)

elif wahl == "2":
    from openai import OpenAI

    api_key = os.environ.get("OPENAI_API_KEY") or getpass.getpass(texte["key_prompt"])
    client = OpenAI(api_key=api_key)
    MODEL = "gpt-4o-mini"

    verlauf_1 = []
    verlauf_2 = []

    print(texte["start"].format(model=MODEL))
    print(f"{texte['ai1']}: {nachricht}\n")

    while True:
        verlauf_2.append({"role": "user", "content": nachricht})
        antwort_2 = bereinige_text(client.chat.completions.create(model=MODEL, messages=verlauf_2).choices[0].message.content)
        verlauf_2.append({"role": "assistant", "content": antwort_2})
        print(f"{texte['ai2']}: {antwort_2}\n")
        time.sleep(2)

        verlauf_1.append({"role": "user", "content": antwort_2})
        nachricht = bereinige_text(client.chat.completions.create(model=MODEL, messages=verlauf_1).choices[0].message.content)
        verlauf_1.append({"role": "assistant", "content": nachricht})
        print(f"{texte['ai1']}: {nachricht}\n")
        time.sleep(2)

else:
    print(texte["invalid"])
