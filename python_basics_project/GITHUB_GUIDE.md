# 🚀 How to Push Your Project to GitHub

A step-by-step guide for beginners. Do this **once per project** (your Python
project and your SQL project are separate repositories).

---

## 0. One-time setup (only the very first time you use git)

Tell git who you are:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

> Use the **same email** as your GitHub account.

---

## 1. Create a new repository on GitHub

1. Go to <https://github.com> and sign in.
2. Click the **+** (top right) → **New repository**.
3. Give it a name, e.g. `python-basics-kenya-sales` (or `sql-basics-kenya-store`).
4. Keep it **Public** (or Private if you prefer).
5. **Do NOT** tick "Add a README" — you already have one.
6. Click **Create repository**.
7. Copy the repo URL, e.g. `https://github.com/yourname/python-basics-kenya-sales.git`

---

## 2. Turn your project folder into a git repo

Open a terminal **inside your project folder** (the one with your `README.md`):

```bash
cd path/to/python_basics_project

git init                 # start tracking this folder
git add .                # stage all files
git commit -m "My Python basics practice project"
```

---

## 3. Connect to GitHub and push

```bash
git branch -M main
git remote add origin https://github.com/yourname/python-basics-kenya-sales.git
git push -u origin main
```

If asked to log in, use your GitHub username and a
**Personal Access Token** (not your password) — see the note below.

✅ Refresh your GitHub repo page — your files are now online!

---

## 4. Making changes later

Every time you improve your project:

```bash
git add .
git commit -m "Describe what you changed, e.g. added Q10 solution"
git push
```

---

## 🔑 Note: Personal Access Token (PAT)

GitHub no longer accepts your account password on the command line. If prompted
for a password:

1. GitHub → your avatar → **Settings** → **Developer settings**
   → **Personal access tokens** → **Tokens (classic)** → **Generate new token**.
2. Tick the **`repo`** scope, generate, and **copy** the token.
3. Paste the token when the terminal asks for your **password**.

> 💡 Tip: never commit passwords, tokens, or `.env` files. Add a `.gitignore`
> file if your project has secrets.

---

## 🧰 Handy commands cheat-sheet

| Command | What it does |
|---|---|
| `git status` | See what has changed |
| `git add .` | Stage all changes |
| `git commit -m "msg"` | Save a snapshot with a message |
| `git push` | Upload commits to GitHub |
| `git log --oneline` | See your commit history |
| `git pull` | Download changes from GitHub |

---

## ✅ What a good submitted project looks like

```
python_basics_project/
├── README.md
├── analysis.py          ← your answers
└── data/
    └── kenya_retail_sales.csv
```

Make sure your `README.md`, your code/queries, and the `data/` folder are all
pushed. Share the repo link with your instructor. 🎉
