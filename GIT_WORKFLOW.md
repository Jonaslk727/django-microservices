# Git Workflow Guide

## Overview
This guide helps you manage the microservices project with Git.

## Initial Commit

```bash
# View what will be committed
git status

# Add all changes
git add .

# Commit with descriptive message
git commit -m "feat: Complete microservices implementation with UserService and Vue.js frontend

- Add UserService with full CRUD operations (port 8003)
- Implement in-memory repositories for Catalog, Orders, and Users services
- Upgrade Catalog and Orders services with complete CRUD endpoints
- Create Vue.js 3 frontend with dashboard (port 5173)
- Add Docker Compose configuration for all services
- Configure CORS and allowed hosts for all services
- Add comprehensive documentation and test scripts
- Include multi-stage Docker builds for optimized containers"

# Push to remote
git push origin main
```

## Branch Strategy

### Feature Branches
```bash
# Create feature branch
git checkout -b feature/database-migration
# or
git switch -c feature/database-migration

# Make changes
git add Services/catalog/products/models.py
git commit -m "feat(catalog): Add PostgreSQL models"

# Push feature branch
git push origin feature/database-migration

# Create pull request on GitHub
# After review and merge:
git checkout main
git pull origin main
git branch -d feature/database-migration
```

### Bug Fix Branches
```bash
# Create bug fix branch
git checkout -b bugfix/cors-headers
# or
git switch -c bugfix/cors-headers

# Make changes
git add Services/catalog/config/settings.py
git commit -m "fix(catalog): Add missing CORS origins"

# Push and create PR
git push origin bugfix/cors-headers
```

## Useful Git Commands

### View Changes
```bash
# See unstaged changes
git diff

# See staged changes
git diff --cached

# See changes in a file
git diff Services/catalog/products/views.py

# See recent commits
git log --oneline -10

# See changes in a commit
git show abc123def
```

### Managing Changes
```bash
# Stage specific file
git add Services/catalog/products/repository.py

# Unstage file
git restore --staged Services/catalog/products/repository.py

# Discard changes in a file
git restore Services/catalog/products/views.py

# Amend last commit
git commit --amend

# Revert a commit
git revert abc123def
```

### Branching
```bash
# List all branches
git branch -a

# Switch branch
git switch main
# or
git checkout main

# Delete local branch
git branch -d feature/my-feature

# Delete remote branch
git push origin --delete feature/my-feature

# Rename branch
git branch -m old-name new-name
```

## Workflow Examples

### Making a Change to Catalog Service
```bash
# 1. Create feature branch
git switch -c feature/catalog-pagination

# 2. Make changes
# Edit Services/catalog/products/views.py
# Edit Services/catalog/products/repository.py

# 3. Test changes
docker-compose up --build

# 4. Stage and commit
git add Services/catalog/
git commit -m "feat(catalog): Add pagination to products endpoint"

# 5. Push to remote
git push origin feature/catalog-pagination

# 6. Create pull request on GitHub
# After approval, merge to main
```

### Hotfix for Production
```bash
# 1. Create hotfix branch from main
git switch -c hotfix/cors-issue

# 2. Make fix
# Edit Services/catalog/config/settings.py

# 3. Test
docker-compose up --build

# 4. Commit
git add Services/catalog/config/settings.py
git commit -m "fix(catalog): Resolve CORS configuration issue"

# 5. Push and merge
git push origin hotfix/cors-issue

# Create PR, merge to main, merge to develop
git switch main
git pull origin main
git push origin main
```

## Commit Message Convention

Use conventional commits format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, semicolons, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Build process, dependencies, etc.

### Scope
- `catalog` - Catalog service
- `orders` - Orders service
- `users` - Users service
- `frontend` - Frontend application
- `docker` - Docker configuration
- `docs` - Documentation

### Examples
```bash
git commit -m "feat(users): Add email validation to user creation"
git commit -m "fix(orders): Handle missing product gracefully"
git commit -m "docs: Add quick start guide"
git commit -m "refactor(frontend): Extract API client logic"
git commit -m "test(catalog): Add repository unit tests"
git commit -m "chore(docker): Update base Python image version"
```

## Keeping Updated

### Pull Latest Changes
```bash
# Get latest from remote
git fetch origin

# Update current branch
git pull origin main

# Or switch to main and update
git switch main
git pull
```

### Merge main into Feature Branch
```bash
git switch feature/my-feature
git fetch origin
git merge origin/main
# Resolve conflicts if any
git add .
git commit -m "Merge main into feature/my-feature"
```

## Tags for Releases

```bash
# Create a tag
git tag -a v1.0.0 -m "Release version 1.0.0"

# List tags
git tag

# Push tags to remote
git push origin v1.0.0
# or push all tags
git push origin --tags

# Delete tag
git tag -d v1.0.0
git push origin --delete v1.0.0
```

## .gitignore

Already configured to ignore:
- `__pycache__/` - Python cache
- `*.pyc` - Compiled Python files
- `.venv/` - Virtual environment
- `node_modules/` - Frontend dependencies
- `dist/` - Frontend build output
- `.env` - Environment variables
- Database files (db.sqlite3)

## Troubleshooting

### Accidentally committed password
```bash
# Remove from history (use with caution!)
git filter-branch --tree-filter 'rm -f Services/*/config/secrets.py' HEAD

# Or reset last commit
git reset --soft HEAD~1
git restore --staged Services/*/config/secrets.py
git add .
git commit -m "Remove secrets"
```

### Merge conflict in Docker files
```bash
# View conflict
git diff Services/catalog/Dockerfile

# Keep local version
git checkout --ours Services/catalog/Dockerfile

# Keep remote version
git checkout --theirs Services/catalog/Dockerfile

# Resolve manually and stage
git add Services/catalog/Dockerfile
git commit
```

### Need to discard all changes
```bash
# Discard all unstaged changes
git restore .

# Discard all including staged
git reset --hard HEAD
```

## GitHub Integration

### Setting up SSH
```bash
# Generate SSH key (if not exists)
ssh-keygen -t ed25519 -C "your@email.com"

# Copy public key to GitHub Settings
# SSH and GPG keys

# Test connection
ssh -T git@github.com
```

### Pull Requests
```bash
# After pushing feature branch
# 1. Go to GitHub
# 2. Click "New Pull Request"
# 3. Compare feature/my-feature with main
# 4. Add description and submit
# 5. Wait for review and CI checks
# 6. Merge when approved
```

### Issues and Linking
```bash
# Reference issue in commit message
git commit -m "fix(catalog): Resolve product search #123"

# Close issue with commit
git commit -m "Close #123: Fix product search endpoint"

# Or in pull request description
"Closes #123"
```

## Best Practices

✅ **DO**
- Commit frequently with meaningful messages
- Create feature branches for new work
- Keep commits small and focused
- Review changes before committing
- Write clear commit messages
- Pull before pushing
- Keep branches up to date with main

❌ **DON'T**
- Commit directly to main branch
- Use vague commit messages ("fix", "update", "stuff")
- Include unrelated changes in one commit
- Push password or secrets
- Force push to main
- Merge without testing
- Leave long-lived branches unmerged

---

For more information:
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com)
- [Conventional Commits](https://www.conventionalcommits.org/)
