#!/bin/bash

# AstroImageCreator - GitHub Upload Setup Script
# This script automates the process of uploading your project to GitHub

echo "========================================="
echo "AstroImageCreator - GitHub Setup"
echo "========================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Error: Git is not installed."
    echo "Please install Git first: https://git-scm.com/downloads"
    exit 1
fi

echo "✓ Git is installed"
echo ""

# Get user information
echo "Enter your GitHub username (default: donelledge):"
read -r USERNAME
USERNAME=${USERNAME:-donelledge}

echo ""
echo "Enter repository name (default: AstroImageCreator):"
read -r REPO_NAME
REPO_NAME=${REPO_NAME:-AstroImageCreator}

echo ""
echo "Configuration:"
echo "  Username: $USERNAME"
echo "  Repository: $REPO_NAME"
echo "  URL: https://github.com/$USERNAME/$REPO_NAME"
echo ""

# Confirm
echo "Is this correct? (y/n)"
read -r CONFIRM
if [ "$CONFIRM" != "y" ]; then
    echo "Setup cancelled."
    exit 0
fi

echo ""
echo "========================================="
echo "Setting up Git repository..."
echo "========================================="

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    echo "→ Initializing Git repository..."
    git init
    echo "✓ Git initialized"
else
    echo "✓ Git repository already exists"
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "→ Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*.so
.Python
env/
venv/

# Output files
*.tif
*.fits
*.jpg
*.png
synthetic_training_data/
train/
output/

# IDEs
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Metadata
*.json
!requirements.json
EOF
    echo "✓ .gitignore created"
fi

# Add all files
echo "→ Adding files to Git..."
git add .
echo "✓ Files added"

# Check if there's anything to commit
if git diff-index --quiet HEAD --; then
    echo "⚠ No changes to commit"
else
    # Commit
    echo "→ Creating initial commit..."
    git commit -m "Initial commit: GalSim synthetic astronomical image generator for StarNet training"
    echo "✓ Initial commit created"
fi

# Set main branch
echo "→ Setting main branch..."
git branch -M main
echo "✓ Branch set to main"

# Add remote
REMOTE_URL="https://github.com/$USERNAME/$REPO_NAME.git"
if git remote | grep -q "origin"; then
    echo "→ Updating remote origin..."
    git remote set-url origin "$REMOTE_URL"
else
    echo "→ Adding remote origin..."
    git remote add origin "$REMOTE_URL"
fi
echo "✓ Remote configured: $REMOTE_URL"

echo ""
echo "========================================="
echo "Ready to push to GitHub!"
echo "========================================="
echo ""
echo "IMPORTANT: Before running this next command, make sure:"
echo "1. You've created the repository on GitHub.com"
echo "2. The repository name matches: $REPO_NAME"
echo ""
echo "To create the repository:"
echo "  1. Go to https://github.com/new"
echo "  2. Repository name: $REPO_NAME"
echo "  3. Choose Public or Private"
echo "  4. DO NOT initialize with README"
echo "  5. Click 'Create repository'"
echo ""
echo "Once created, push with this command:"
echo ""
echo "  git push -u origin main"
echo ""
echo "If prompted for credentials:"
echo "  Username: $USERNAME"
echo "  Password: Use a Personal Access Token (not password)"
echo ""
echo "To create a token:"
echo "  https://github.com/settings/tokens"
echo ""
echo "Would you like to push now? (y/n)"
read -r PUSH_NOW

if [ "$PUSH_NOW" = "y" ]; then
    echo ""
    echo "→ Pushing to GitHub..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "========================================="
        echo "✓ SUCCESS! Repository uploaded!"
        echo "========================================="
        echo ""
        echo "View your repository at:"
        echo "  https://github.com/$USERNAME/$REPO_NAME"
        echo ""
    else
        echo ""
        echo "⚠ Push failed. Common issues:"
        echo "  1. Repository doesn't exist on GitHub yet"
        echo "  2. Authentication failed (need Personal Access Token)"
        echo "  3. Network connection issue"
        echo ""
        echo "Try again with: git push -u origin main"
    fi
else
    echo ""
    echo "Setup complete! When ready to push, run:"
    echo "  git push -u origin main"
fi

echo ""
echo "========================================="
echo "Next Steps:"
echo "========================================="
echo ""
echo "1. Go to your repository: https://github.com/$USERNAME/$REPO_NAME"
echo "2. Add topics: astronomy, astrophotography, galsim, machine-learning"
echo "3. Add description in 'About' section"
echo "4. Share with the community!"
echo ""
echo "Happy coding! 🌟"
