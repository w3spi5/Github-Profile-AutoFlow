# 🚀 GitHub Profile README Updater

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Automated-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Keep your GitHub profile fresh and up-to-date! This tool automatically updates your GitHub profile README with your latest repositories, statistics, and activity using GitHub Actions.

## ✨ Features

- 🔄 **Automatic Updates**: Runs daily (or on-demand) via GitHub Actions
- 📊 **Dynamic Statistics**: Shows your total stars, forks, repos, followers, and more
- 💻 **Language Stats**: Displays your most-used programming languages
- 📂 **Repository Showcase**: Lists your latest repositories with descriptions
- 🎨 **Customizable**: Multiple display modes (table or cards) and filtering options
- 🚫 **Smart Filtering**: Optionally exclude forks and archived repositories
- ⚡ **Fast**: Uses GitHub API for efficient data fetching
- 🔐 **Secure**: Uses GitHub tokens for authentication

## 🎯 Quick Start

### Step 1: Create Your Profile Repository

1. Create a new repository with **your GitHub username** as the repository name
   - For example, if your username is `johndoe`, create a repo called `johndoe`
2. Make sure the repository is **public**
3. Clone this repository or copy its files to your profile repository

### Step 2: Customize Your Template

1. Edit `README.template.md` with your personal information:
   - Replace `[Your Name]` with your actual name
   - Update the "About Me" section
   - Add your social media links
   - Customize the quote or any other section

2. Keep the placeholders intact (they will be replaced automatically):
   ```markdown
   <!-- STATS -->
   <!-- LANGUAGES -->
   <!-- REPOSITORIES -->
   <!-- LAST_UPDATE -->
   ```

### Step 3: Configure the Workflow

The GitHub Action is already configured in `.github/workflows/update-readme.yml`.

It will:
- ✅ Run automatically every day at midnight UTC
- ✅ Run on every push to the main branch
- ✅ Allow manual triggers from the Actions tab

**No additional configuration needed!** The workflow automatically uses:
- Your GitHub username from the repository owner
- The built-in `GITHUB_TOKEN` for API access

### Step 4: Test It!

You can test the script locally before pushing:

```bash
# Install dependencies
pip install -r requirements.txt

# Set your username
export GITHUB_USERNAME=your-username

# Run the script
python update_readme.py
```

Or trigger it manually on GitHub:
1. Go to the **Actions** tab in your repository
2. Select **Update README** workflow
3. Click **Run workflow**

### Step 5: Push and Watch the Magic! ✨

```bash
git add .
git commit -m "Set up dynamic GitHub profile README"
git push origin main
```

Within seconds, your README will be automatically updated with your latest repositories!

## 🎨 Customization Options

You can customize the behavior by setting environment variables in the workflow file or when running locally.

### Available Options

| Variable | Default | Description |
|----------|---------|-------------|
| `GITHUB_USERNAME` | *required* | Your GitHub username |
| `GITHUB_TOKEN` | optional | GitHub token for higher API rate limits |
| `TEMPLATE_PATH` | `README.template.md` | Path to your template file |
| `OUTPUT_PATH` | `README.md` | Path to output README |
| `MAX_REPOS` | `10` | Maximum repositories to display |
| `DISPLAY_MODE` | `table` | Display mode: `table` or `cards` |
| `EXCLUDE_FORKS` | `true` | Exclude forked repositories |
| `EXCLUDE_ARCHIVED` | `true` | Exclude archived repositories |
| `SHOW_STATS` | `true` | Show statistics section |
| `SHOW_LANGUAGES` | `true` | Show programming languages |

### Example: Custom Configuration

Edit `.github/workflows/update-readme.yml`:

```yaml
- name: Update README
  env:
    GITHUB_USERNAME: ${{ github.repository_owner }}
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    MAX_REPOS: 15
    DISPLAY_MODE: cards
    EXCLUDE_FORKS: false
  run: |
    python update_readme.py
```

## 📋 Template Placeholders

Use these placeholders in your `README.template.md`:

| Placeholder | Description |
|-------------|-------------|
| `<!-- STATS -->` | Replaced with GitHub statistics (repos, stars, forks, followers) |
| `<!-- LANGUAGES -->` | Replaced with most-used programming languages |
| `<!-- REPOSITORIES -->` | Replaced with repository list (table or cards) |
| `<!-- LAST_UPDATE -->` | Replaced with last update timestamp |

## 🎭 Display Modes

### Table Mode (Default)

Shows repositories in a clean, compact table format:

| Repository | Description | Language | Stars | Forks |
|------------|-------------|----------|-------|-------|
| [project-name](url) | Description here | Python | ⭐ 42 | 🔱 7 |

### Cards Mode

Shows repositories as individual cards with more detail:

```markdown
### [project-name](url)
Description here

**Language:** Python | ⭐ 42 | 🔱 7
```

Set via: `DISPLAY_MODE=cards`

## 🔧 Local Development

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/your-username.git
cd your-username

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy example environment file
cp .env.example .env

# Edit .env with your details
nano .env
```

### Run

```bash
# Make sure your .env is configured
python update_readme.py
```

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests
- 📖 Improve documentation

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Inspiration

Inspired by the awesome GitHub profile README trend and the need for automatically updated profiles that stay fresh with your latest work.

## 💡 Tips & Tricks

1. **Higher API Rate Limits**: Generate a personal access token at https://github.com/settings/tokens (no scopes needed for public repos) and add it as `GITHUB_TOKEN` secret in your repository settings.

2. **Change Update Frequency**: Modify the cron schedule in `.github/workflows/update-readme.yml`:
   ```yaml
   schedule:
     - cron: '0 */6 * * *'  # Every 6 hours
     - cron: '0 0 * * 1'    # Every Monday
   ```

3. **Multiple Templates**: Create different templates for different purposes and switch between them using the `TEMPLATE_PATH` variable.

4. **Pin Specific Repos**: Modify the `update_readme.py` script to prioritize or pin specific repositories to always show first.

## 🙋 FAQ

**Q: Why isn't my README updating?**
A: Check the Actions tab for any errors. Make sure the workflow file is in `.github/workflows/` and the repository name matches your username.

**Q: Can I use this for organization profiles?**
A: Yes! Just set `GITHUB_USERNAME` to the organization name.

**Q: How do I exclude specific repositories?**
A: You can modify the `filter_repos()` function in `update_readme.py` to add custom filters.

**Q: Is my GitHub token secure?**
A: Yes! When using GitHub Actions, tokens are stored as secrets and never exposed in logs.

---

<div align="center">

**Made with ❤️ for the GitHub community**

If you find this useful, give it a ⭐!

</div>
