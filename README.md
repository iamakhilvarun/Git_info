# 🐙 GitHub CLI

A Python-based command-line tool that fetches and displays GitHub user profile information, repository details, and ASCII art representations of GitHub avatars using the GitHub REST API.

## ✨ Features

- **GitHub Profile Information** – Fetches username, name, bio, followers, following, and public repository count.
- **ASCII Avatar** – Downloads the user's GitHub profile picture and converts it into ASCII art using Pillow.
- **Repository Overview** – Displays repository names, descriptions, stars, forks, and primary programming languages.
- **Repository Dates** – Shows repository creation and last update dates.
- **Repository Links** – Provides direct links to individual GitHub repositories.
- **GitHub API Integration** – Retrieves real-time information using the GitHub REST API.
- **Authentication** – Uses a Personal Access Token to authenticate API requests.

## 🛠️ Tech Stack

- **Python** – Core programming language.
- **Requests** – Making HTTP requests to the GitHub REST API.
- **Pillow (PIL)** – Image processing and ASCII art conversion.
- **Python-dotenv** – Managing environment variables.
- **GitHub REST API** – Fetching GitHub profile and repository information.

## 📁 Project Structure

```text
github_cli/
│
├── ascii/
│   └── ascii_converter.py
│
├── Display/
│   └── avatar.py
│
├── Repository/
│   └── repository_overview.py
│
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/iamakhilvarun/github_cli.git
```

### 2. Navigate to the project directory

```bash
cd github_cli
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux/macOS:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your GitHub token

Create a `.env` file in the root directory:

```env
GITHUB_TOKEN=your_github_personal_access_token
```

Make sure `.env` is included in `.gitignore` so your token is never pushed to GitHub.

### 6. Run the project

```bash
python main.py
```

Enter a GitHub username when prompted to retrieve their profile and repository information.

## 🔑 GitHub API Authentication

This project uses GitHub Personal Access Token authentication to make authenticated API requests and access a higher API rate limit.

A token with read-only access to public repository information is sufficient.

## 🚀 Future Improvements

- Repository sorting based on stars and forks.
- Total stars and repository statistics.
- Programming language distribution.
- Improved terminal interface.
- Better error handling and API pagination.

## 👨‍💻 Author

**Akhil**

- GitHub: [@iamakhilvarun](https://github.com/iamakhilvarun)

---

*Built as a hands-on Python project to explore REST APIs, image processing, modular programming, and command-line application development.*
