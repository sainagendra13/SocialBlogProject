# PuppyCompanyBlog 🐾

A full-featured social blogging platform built with Flask, allowing users to register, log in, write blog posts, customize their profiles, and interact with a community. 

## 🚀 Features
- **User Authentication**: Secure registration, login, and logout tracking.
- **Profile Customization**: Users can update their username, email, and profile pictures.
- **Blog Management**: Full CRUD functionality (Create, Read, Update, Delete) for blog posts.
- **Pagination**: Clean, organized display of community posts.

---

## 🛠️ Tech Stack
- **Backend**: Python, Flask
- **Database**: SQLAlchemy (SQLite for development)
- **Frontend**: Bootstrap 4/5, HTML5, CSS3
- **Deployment**: PythonAnywhere

---

## 📂 Project Structure
```text
mysite/
├── PuppyCompanyBlog/      # Core application package
│   ├── core/              # Views for main site navigation (Home, Info)
│   ├── error_pages/       # Custom 404 & 403 error handlers
│   ├── models.py          # SQLAlchemy database models
│   ├── posts/             # Views and forms for blog posts
│   ├── static/            # CSS, images, and user profile pictures
│   ├── templates/         # HTML template layouts
│   └── users/             # Views, forms, and handlers for user accounts
├── app.py                 # Main application entry point
├── .env                   # Environment variables (Secret keys, database configs)
└── requirements.txt       # Project dependencies
```

---

## 💻 Local Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd PuppyCompanyBlog
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Environment Variables:**
   Create a `.env` file in the root directory:
   ```text
   FLASK_APP=app.py
   SECRET_KEY=your_fallback_secret_key
   ```

5. **Run the application:**
   ```bash
   flask run
   ```

---

## 🌐 Deployment on PythonAnywhere

To host this project on PythonAnywhere, follow these steps to manage directory limits:

### 1. Uploading Files via ZIP Archive
Because the PythonAnywhere web interface only accepts single file uploads, compress your local files:
- Compress your project folder into a `mysite.zip` file.
- Go to the **Files** tab on PythonAnywhere and click **Upload a file** to upload `mysite.zip`.
- Open a **Bash Console** and run:
  ```bash
  unzip mysite.zip
  ```

### 2. Setting Up the Environment File (`.env`)
- Upload your `.env` file directly into the `/home/YOUR_USERNAME/mysite/` folder.
- Go to the **Web** tab on PythonAnywhere.
- Scroll down to the **良好な設定 (Configuration)** / **Code** section.
- Toggle **"Load environment variables from .env file"** to **Enabled**.
- Click the green **Reload** button at the top of the Web tab.
