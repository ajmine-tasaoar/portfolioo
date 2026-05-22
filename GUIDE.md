# 🚀 Your Portfolio Website — Complete Beginner's Guide

---

## 📁 YOUR PROJECT STRUCTURE

When you're done setting up, your folder will look like this:

```
portfolio/
├── app.py                  ← The Python brain of your website
├── requirements.txt        ← List of Python packages needed
├── templates/
│   └── index.html          ← The HTML of your website
└── static/
    ├── css/
    │   └── style.css       ← All the colors, fonts, animations
    └── js/
        └── main.js         ← The interactive JavaScript
```

---

## ✅ STEP 1: Install Python

1. Go to **https://www.python.org/downloads/**
2. Click the big yellow **"Download Python"** button
3. Run the installer
4. ⚠️ IMPORTANT: On the first screen, check the box that says **"Add Python to PATH"**
5. Click **"Install Now"**
6. To test: open a terminal and type `python --version`
   You should see something like: `Python 3.12.0`

---

## ✅ STEP 2: Install VS Code (Free Code Editor)

1. Go to **https://code.visualstudio.com/**
2. Download and install it
3. Open VS Code
4. It's your main tool for editing the website files

---

## ✅ STEP 3: Set Up Your Project

### A) Create the folder structure

1. On your computer, create a new folder called **`portfolio`**
2. Inside it, create these folders:
   - `templates`
   - `static` → inside `static` create `css` and `js` folders

### B) Copy your files

Move the files you downloaded from Claude into the right places:
- `app.py` → into `portfolio/`
- `requirements.txt` → into `portfolio/`
- `index.html` → into `portfolio/templates/`
- `style.css` → into `portfolio/static/css/`
- `main.js` → into `portfolio/static/js/`

---

## ✅ STEP 4: Open Terminal / Command Prompt

**On Windows:** Press `Windows + R`, type `cmd`, press Enter
**On Mac:** Press `Cmd + Space`, type `Terminal`, press Enter

Navigate to your project folder:
```bash
cd path/to/your/portfolio
```
For example:
```bash
cd C:\Users\YourName\Desktop\portfolio
```

---

## ✅ STEP 5: Install Flask

In the terminal, type this command and press Enter:

```bash
pip install flask
```

You'll see some text downloading. That's normal! Wait for it to finish.

---

## ✅ STEP 6: Run Your Website!

In the same terminal, type:

```bash
python app.py
```

You'll see something like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Now open your browser and go to:
**http://127.0.0.1:5000**

🎉 **Your portfolio website is LIVE!** (only on your computer for now)

To stop the server: press **Ctrl + C** in the terminal.

---

## ✅ STEP 7: Personalize Your Website

Open each file in VS Code and change these things:

### In `templates/index.html`:
- Replace `[Your Name]` → your actual name (appears ~6 times, use Find & Replace: Ctrl+H)
- Replace `[Your City, Country]` → your location
- Replace `youremail@example.com` → your email
- Replace `yourusername` in the GitHub link → your GitHub username
- Update project descriptions to describe YOUR projects

### In `app.py`:
- Find the chatbot responses and update `[Your Name]` to your name
- Update `youremail@example.com` in the responses too

### Adding YOUR Photo:
1. Get a photo of yourself (JPG or PNG)
2. Put it in `portfolio/static/images/` folder, name it `photo.jpg`
3. In `index.html`, find the `img-placeholder` div and replace it with:
```html
<img src="{{ url_for('static', filename='images/photo.jpg') }}" alt="Your Name" style="width:100%;height:100%;object-fit:cover;border-radius:16px;">
```

### Changing Colors:
- Open `static/css/style.css`
- At the top, find `:root { ... }` — change `--accent` to your favorite color!

---

## ✅ STEP 8: Test the Chatbot

1. Click the purple chat button (bottom-right corner)
2. Try typing: "Hello", "What are your skills?", "Tell me about your projects"
3. The bot will respond based on what you set up

---

## 🌍 STEP 9: Publish Online (When You're Ready)

### Free Option: PythonAnywhere
1. Go to **https://www.pythonanywhere.com/**
2. Sign up for a FREE account
3. You'll get a URL like: `yourusername.pythonanywhere.com`
4. Upload your files there using their dashboard
5. Follow their beginner guide at: https://help.pythonanywhere.com/pages/Flask/

### With a Domain (Paid - when you're ready):
1. Buy a domain at **Namecheap** (~$10/year)
2. Get hosting at **Railway.app** or **Render.com** (affordable)
3. Connect your domain to your hosting

---

## 🛠️ TROUBLESHOOTING

| Problem | Solution |
|---------|----------|
| `python` not recognized | Make sure you checked "Add to PATH" during install |
| `pip` not recognized | Try `pip3` instead of `pip` |
| Website not loading | Make sure the terminal shows "Running on..." and use http not https |
| Changes not showing | Save the file in VS Code, then refresh the browser |
| Port already in use | Restart your computer or change port in app.py: `app.run(port=5001)` |

---

## 💡 TIPS FOR BEGINNERS

- **Save your files**: After editing in VS Code, always press `Ctrl+S`
- **Refresh browser**: After saving changes, press `Ctrl+Shift+R` in the browser
- **Read error messages**: They usually tell you exactly what's wrong
- **Google is your friend**: Copy any error message and search it — millions of developers had the same issue!
- **Make small changes**: Change one thing at a time and test it

---

## 🎯 WHAT EACH FILE DOES

| File | Language | What it does |
|------|----------|--------------|
| `app.py` | Python | Runs the web server, handles chatbot |
| `index.html` | HTML | The structure/content of the page |
| `style.css` | CSS | Colors, fonts, layout, animations |
| `main.js` | JavaScript | Interactivity (typing effect, chatbot UI, scroll animations) |

---

*Built with ❤️ using Python + Flask*
