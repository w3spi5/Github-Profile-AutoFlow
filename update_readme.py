#!/usr/bin/env python3
"""
GitHub Profile README Updater
Automatically updates your GitHub profile README with your latest repositories
"""

import os
import sys
import json
import requests
from datetime import datetime
from typing import List, Dict, Optional


class GitHubProfileUpdater:
    """Handles fetching GitHub data and generating README content"""

    def __init__(self, username: str, token: Optional[str] = None):
        self.username = username
        self.token = token
        self.headers = {}

        if token:
            self.headers['Authorization'] = f'token {token}'

        self.api_base = 'https://api.github.com'

    def fetch_user_data(self) -> Dict:
        """Fetch user profile data from GitHub API"""
        url = f'{self.api_base}/users/{self.username}'
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def fetch_repositories(self, max_repos: int = 100) -> List[Dict]:
        """Fetch user repositories from GitHub API"""
        repos = []
        page = 1
        per_page = 100

        while len(repos) < max_repos:
            url = f'{self.api_base}/users/{self.username}/repos'
            params = {
                'per_page': per_page,
                'page': page,
                'sort': 'updated',
                'direction': 'desc'
            }

            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()

            page_repos = response.json()
            if not page_repos:
                break

            repos.extend(page_repos)
            page += 1

            if len(page_repos) < per_page:
                break

        return repos[:max_repos]

    def filter_repos(self, repos: List[Dict], exclude_forks: bool = True,
                     exclude_archived: bool = True) -> List[Dict]:
        """Filter repositories based on criteria"""
        filtered = repos

        if exclude_forks:
            filtered = [r for r in filtered if not r['fork']]

        if exclude_archived:
            filtered = [r for r in filtered if not r['archived']]

        return filtered

    def generate_repo_card(self, repo: Dict) -> str:
        """Generate a markdown card for a repository"""
        name = repo['name']
        description = repo['description'] or 'No description provided'
        url = repo['html_url']
        language = repo['language'] or 'N/A'
        stars = repo['stargazers_count']
        forks = repo['forks_count']

        # Truncate long descriptions
        if len(description) > 100:
            description = description[:97] + '...'

        card = f"""
### [{name}]({url})
{description}

**Language:** {language} | ⭐ {stars} | 🔱 {forks}
"""
        return card

    def generate_repo_table(self, repos: List[Dict]) -> str:
        """Generate a markdown table for repositories"""
        if not repos:
            return "No repositories found."

        table = """
| Repository | Description | Language | Stars | Forks |
|------------|-------------|----------|-------|-------|
"""

        for repo in repos:
            name = repo['name']
            url = repo['html_url']
            description = repo['description'] or 'N/A'
            language = repo['language'] or 'N/A'
            stars = repo['stargazers_count']
            forks = repo['forks_count']

            # Truncate long descriptions
            if len(description) > 60:
                description = description[:57] + '...'

            # Escape pipe characters in description
            description = description.replace('|', '\\|')

            table += f"| [{name}]({url}) | {description} | {language} | ⭐ {stars} | 🔱 {forks} |\n"

        return table

    def generate_stats_section(self, user_data: Dict, repos: List[Dict]) -> str:
        """Generate statistics section"""
        total_stars = sum(repo['stargazers_count'] for repo in repos)
        total_forks = sum(repo['forks_count'] for repo in repos)
        public_repos = user_data.get('public_repos', len(repos))
        followers = user_data.get('followers', 0)
        following = user_data.get('following', 0)

        stats = f"""
## 📊 GitHub Stats

- 📦 Public Repositories: **{public_repos}**
- ⭐ Total Stars: **{total_stars}**
- 🔱 Total Forks: **{total_forks}**
- 👥 Followers: **{followers}**
- 👤 Following: **{following}**
"""
        return stats

    def generate_language_stats(self, repos: List[Dict]) -> str:
        """Generate programming language statistics"""
        languages = {}

        for repo in repos:
            lang = repo['language']
            if lang:
                languages[lang] = languages.get(lang, 0) + 1

        if not languages:
            return ""

        # Sort by count
        sorted_langs = sorted(languages.items(), key=lambda x: x[1], reverse=True)

        stats = "\n## 💻 Most Used Languages\n\n"
        for lang, count in sorted_langs[:10]:
            stats += f"- **{lang}**: {count} repositories\n"

        return stats

    def update_readme(self, template_path: str, output_path: str,
                      max_repos: int = 10, display_mode: str = 'table',
                      exclude_forks: bool = True, exclude_archived: bool = True,
                      show_stats: bool = True, show_languages: bool = True):
        """Main method to update README"""
        print(f"🔄 Fetching data for user: {self.username}")

        # Fetch data
        user_data = self.fetch_user_data()
        print(f"✅ User data fetched")

        all_repos = self.fetch_repositories()
        print(f"✅ Found {len(all_repos)} repositories")

        # Filter repositories
        filtered_repos = self.filter_repos(all_repos, exclude_forks, exclude_archived)
        print(f"✅ Filtered to {len(filtered_repos)} repositories")

        # Generate sections
        sections = {}

        if show_stats:
            sections['STATS'] = self.generate_stats_section(user_data, filtered_repos)

        if show_languages:
            sections['LANGUAGES'] = self.generate_language_stats(filtered_repos)

        # Generate repository section
        display_repos = filtered_repos[:max_repos]
        if display_mode == 'table':
            sections['REPOSITORIES'] = self.generate_repo_table(display_repos)
        else:
            sections['REPOSITORIES'] = '\n'.join(
                self.generate_repo_card(repo) for repo in display_repos
            )

        # Add last update timestamp
        sections['LAST_UPDATE'] = f"*Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC*"

        # Read template
        with open(template_path, 'r', encoding='utf-8') as f:
            template = f.read()

        # Replace placeholders
        output = template
        for key, value in sections.items():
            placeholder = f"<!-- {key} -->"
            if placeholder in output:
                output = output.replace(placeholder, value)

        # Write output
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(output)

        print(f"✅ README updated successfully: {output_path}")


def main():
    """Main entry point"""
    # Get configuration from environment variables
    username = os.getenv('GITHUB_USERNAME')
    token = os.getenv('GITHUB_TOKEN')

    if not username:
        print("❌ Error: GITHUB_USERNAME environment variable not set")
        sys.exit(1)

    # Configuration options
    template_path = os.getenv('TEMPLATE_PATH', 'README.template.md')
    output_path = os.getenv('OUTPUT_PATH', 'README.md')
    max_repos = int(os.getenv('MAX_REPOS', '10'))
    display_mode = os.getenv('DISPLAY_MODE', 'table')  # 'table' or 'cards'
    exclude_forks = os.getenv('EXCLUDE_FORKS', 'true').lower() == 'true'
    exclude_archived = os.getenv('EXCLUDE_ARCHIVED', 'true').lower() == 'true'
    show_stats = os.getenv('SHOW_STATS', 'true').lower() == 'true'
    show_languages = os.getenv('SHOW_LANGUAGES', 'true').lower() == 'true'

    try:
        updater = GitHubProfileUpdater(username, token)
        updater.update_readme(
            template_path=template_path,
            output_path=output_path,
            max_repos=max_repos,
            display_mode=display_mode,
            exclude_forks=exclude_forks,
            exclude_archived=exclude_archived,
            show_stats=show_stats,
            show_languages=show_languages
        )

        print("\n🎉 Done!")

    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
