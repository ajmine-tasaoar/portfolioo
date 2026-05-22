from flask import Flask, render_template, request, jsonify
import random, re

app = Flask(__name__)

responses = {
    r"hello|hi|hey|greetings|sup|what'?s up": [
        "Hey there! 👋 Great to meet you. I'm Tasin's virtual assistant. Ask me about his skills, projects, education, or how to get in touch!",
        "Hi! Welcome to Ajmine Tasaoar Tasin's portfolio. What would you like to know about him?"
    ],
    r"who are you|who is (this|he|tasin)|about (you|him)|introduce": [
        "I'm the portfolio bot for Ajmine Tasaoar Tasin — a CSE undergraduate at AIUB, Bangladesh 🇧🇩. He's a passionate developer who loves building things with Python, Flask, and web technologies!",
        "Ajmine Tasaoar Tasin is a Computer Science & Engineering student at AIUB, Dhaka. He loves coding, problem-solving, and creating clean, functional software."
    ],
    r"skill|know|technolog|tech stack|language|code|program": [
        "Great question! Tasin's core skills include:\n🐍 Python — his primary language\n⚗️ Flask — for web apps & APIs\n🌐 HTML, CSS, JavaScript — frontend\n🗄️ SQL & Databases\n🔧 Git & GitHub\nHe also knows C, C++, OOP, and Data Structures from his CSE studies!",
        "Tasin works mainly with Python, Flask, HTML/CSS, JavaScript, and SQL. He's always learning new things as part of his CSE degree at AIUB!"
    ],
    r"project|portfolio|built|work|show me": [
        "Tasin has built this portfolio website itself — powered by Python Flask with animations, a chatbot, and responsive design! Scroll up to check out the Projects section for more. His GitHub also has more: github.com/ajmine-tasaoar",
        "You can see Tasin's projects right on this page! He's currently a student so projects are growing. Check his GitHub at github.com/ajmine-tasaoar for all his code."
    ],
    r"contact|email|reach|message|hire|collab": [
        "You can reach Tasin at:\n📧 ajminetasaoartasin@gmail.com\n💼 LinkedIn: linkedin.com/in/ajmine-tasaoar-tasin-03842227a\n🐙 GitHub: github.com/ajmine-tasaoar\nOr just use the contact form on this page!",
        "Drop Tasin an email at ajminetasaoartasin@gmail.com or connect on LinkedIn. He's always open to interesting opportunities and collaborations!"
    ],
    r"education|study|university|degree|college|aiub|student": [
        "Tasin is currently pursuing a B.Sc. in Computer Science & Engineering at AIUB (American International University–Bangladesh) in Dhaka 🎓",
        "He's a CSE undergrad at AIUB, Bangladesh — studying algorithms, software engineering, databases, and much more!"
    ],
    r"where|location|country|city|live|from|bangladesh": [
        "Tasin is from Dhaka, Bangladesh 🇧🇩 — a proud Bangladeshi developer!",
        "He's based in Dhaka, Bangladesh. Always happy to work with people from around the world though! 🌍"
    ],
    r"github|repo|code|repository": [
        "You can find all of Tasin's code and projects on GitHub: github.com/ajmine-tasaoar — give it a follow! ⭐",
        "Check out github.com/ajmine-tasaoar to see Tasin's repositories and open-source contributions!"
    ],
    r"linkedin": [
        "Connect with Tasin on LinkedIn: linkedin.com/in/ajmine-tasaoar-tasin-03842227a 💼",
        "Tasin is on LinkedIn at linkedin.com/in/ajmine-tasaoar-tasin-03842227a — feel free to connect!"
    ],
    r"facebook|fb|social": [
        "Tasin is also on Facebook: facebook.com/ajmine.tasaoar.tasin 👋",
        "Find Tasin on Facebook at facebook.com/ajmine.tasaoar.tasin — say hello!"
    ],
    r"hobby|hobbies|interest|free time|fun|passion": [
        "Outside of coding, Tasin enjoys exploring new technologies, solving algorithmic problems, and working on creative side projects. He's the type who codes for fun too! 😄",
        "Tasin is passionate about tech, problem-solving, and continuous learning. Give him a good programming challenge and he's happy!"
    ],
    r"intern|job|opportunit|freelance|hire|availab": [
        "Yes! Tasin is actively open to internships, freelance projects, and collaborative opportunities. Reach out at ajminetasaoartasin@gmail.com — he'd love to hear from you!",
        "Tasin is available for internships and freelance work. He brings fresh energy, a solid CS foundation, and a genuine love for building things. Contact him via the form on this page!"
    ],
    r"bye|goodbye|see you|later|thanks|thank you|cheers": [
        "Thanks for stopping by! Hope you enjoyed Tasin's portfolio. Feel free to reach out anytime 😊",
        "Goodbye! Don't forget to check the contact form if you want to connect with Tasin. Have a great day! 🎉"
    ],
}

def get_bot_response(user_input):
    text = user_input.lower().strip()
    for pattern, replies in responses.items():
        if re.search(pattern, text):
            return random.choice(replies)
    return "Hmm, I'm not sure about that one 🤔 Try asking about Tasin's skills, projects, education, GitHub, or how to contact him!"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "").strip()
    if not user_msg:
        return jsonify({"response": "Please type something!"})
    return jsonify({"response": get_bot_response(user_msg)})

if __name__ == "__main__":
    app.run(debug=True)
