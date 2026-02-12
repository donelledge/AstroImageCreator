# How to Upload to Your GitHub Repository

## Step-by-Step Guide to Create AstroImageCreator Repository

### Option 1: Using GitHub Website + Git Command Line (Recommended)

#### Step 1: Create the Repository on GitHub

1. Go to https://github.com/donelledge
2. Click the **"+"** button in the top right corner
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `AstroImageCreator`
   - **Description**: "GalSim-based synthetic astronomical image generator for StarNet training data"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we'll add these)
5. Click **"Create repository"**

#### Step 2: Prepare Your Local Files

Open a terminal and navigate to where you downloaded the files:

```bash
# Create a new directory for your project
mkdir ~/AstroImageCreator
cd ~/AstroImageCreator

# Copy the Python scripts (assuming they're in your Downloads)
# Adjust the path if they're somewhere else
cp ~/Downloads/galsim_generator.py .
cp ~/Downloads/batch_generator.py .
cp ~/Downloads/visualize_training_data.py .
cp ~/Downloads/README_GALSIM.md README.md
cp ~/Downloads/PROJECT_SUMMARY.md .
```

#### Step 3: Initialize Git Repository

```bash
# Initialize git in this directory
git init

# Add all files
git add .

# Make your first commit
git commit -m "Initial commit: GalSim synthetic image generator"
```

#### Step 4: Connect to GitHub and Push

```bash
# Add your GitHub repository as remote
# Replace 'donelledge' with your username if different
git remote add origin https://github.com/donelledge/AstroImageCreator.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

**If prompted for credentials**:
- Username: `donelledge`
- Password: Use a **Personal Access Token** (not your GitHub password)

#### Step 5: Create a Personal Access Token (if needed)

If you don't have a token:

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "AstroImageCreator"
4. Select scopes: Check **repo** (full control of private repositories)
5. Click "Generate token"
6. **COPY THE TOKEN** (you won't see it again!)
7. Use this token as your password when pushing

---

### Option 2: Using GitHub Desktop (Easiest for Beginners)

#### Step 1: Install GitHub Desktop

Download from: https://desktop.github.com/

#### Step 2: Sign in to GitHub Desktop

- Open GitHub Desktop
- Sign in with your GitHub account

#### Step 3: Create Repository

1. Click **"File"** → **"New Repository"**
2. Name: `AstroImageCreator`
3. Local path: Choose where you want it
4. Click **"Create Repository"**

#### Step 4: Add Your Files

1. Copy all your downloaded files into the repository folder:
   - `galsim_generator.py`
   - `batch_generator.py`
   - `visualize_training_data.py`
   - `README_GALSIM.md` (rename to `README.md`)
   - `PROJECT_SUMMARY.md`

2. Rename `README_GALSIM.md` to `README.md`

#### Step 5: Commit and Push

1. In GitHub Desktop, you'll see all the new files listed
2. Add a commit message: "Initial commit: GalSim synthetic image generator"
3. Click **"Commit to main"**
4. Click **"Publish repository"**
5. Choose Public or Private
6. Click **"Publish repository"**

Done! Your repository is now on GitHub!

---

### Option 3: Using VS Code with Git Extension

#### Step 1: Install VS Code

Download from: https://code.visualstudio.com/

#### Step 2: Open Folder

1. Open VS Code
2. File → Open Folder
3. Create/select `AstroImageCreator` folder
4. Copy your files into this folder

#### Step 3: Initialize Git

1. Click the Source Control icon (left sidebar)
2. Click "Initialize Repository"
3. Stage all files (click the "+" next to each file)
4. Add commit message: "Initial commit: GalSim synthetic image generator"
5. Click the checkmark to commit

#### Step 4: Push to GitHub

1. Click the "..." menu in Source Control
2. Select "Remote" → "Add Remote"
3. Enter: `https://github.com/donelledge/AstroImageCreator.git`
4. Name it: `origin`
5. Click "Publish Branch"
6. Sign in to GitHub when prompted

---

## Recommended Repository Structure

Your repository should look like this:

```
AstroImageCreator/
├── README.md                          # Main documentation
├── PROJECT_SUMMARY.md                 # Detailed project overview
├── galsim_generator.py                # Core generator
├── batch_generator.py                 # Batch processing
├── visualize_training_data.py         # Visualization tools
├── .gitignore                         # Files to ignore
├── requirements.txt                   # Python dependencies
├── LICENSE                            # License file
├── examples/                          # Example scripts
│   └── quick_start.py
└── docs/                              # Additional documentation
    └── USAGE.md
```

---

## Important Files to Add

### .gitignore

Create a `.gitignore` file to exclude unnecessary files:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Output files
*.tif
*.fits
*.jpg
*.png
synthetic_training_data/
train/
output/

# Jupyter
.ipynb_checkpoints/
*.ipynb

# OS
.DS_Store
Thumbs.db

# Metadata
*.json
!requirements.json
```

### requirements.txt

Create a `requirements.txt` file:

```
galsim>=2.8.0
numpy>=1.20.0
astropy>=5.0.0
pillow>=9.0.0
matplotlib>=3.5.0
scipy>=1.7.0
```

### LICENSE

Choose a license (I recommend MIT for open source):

```
MIT License

Copyright (c) 2026 Don Elledge

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## After Upload: Make it Professional

### Add Topics/Tags

On your GitHub repository page:
1. Click the gear icon next to "About"
2. Add topics: `astronomy`, `astrophotography`, `galsim`, `synthetic-data`, `image-generation`, `machine-learning`, `starnet`, `training-data`

### Add Description

In the "About" section:
- Description: "🌟 Generate high-fidelity synthetic astronomical images for StarNet training using GalSim"
- Website: (your personal website if you have one)

### Create a Nice README

Your README.md should have:
- Project title and badges
- Quick description
- Installation instructions
- Usage examples
- Screenshots/example images
- Contributing guidelines
- License

---

## Git Commands Quick Reference

```bash
# See what files have changed
git status

# Add specific file
git add filename.py

# Add all files
git add .

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push

# Pull latest changes
git pull

# Create new branch
git checkout -b new-feature

# Switch branches
git checkout main

# See commit history
git log

# Undo last commit (keep changes)
git reset --soft HEAD~1

# See remote repositories
git remote -v
```

---

## Troubleshooting

### "Permission denied (publickey)" Error

You need to set up SSH keys or use HTTPS with a personal access token.

**Quick fix**: Use HTTPS instead:
```bash
git remote set-url origin https://github.com/donelledge/AstroImageCreator.git
```

### "Updates were rejected" Error

```bash
# Pull first, then push
git pull origin main --rebase
git push
```

### Large File Warning

If you accidentally added large image files:
```bash
# Remove from git but keep locally
git rm --cached filename.tif

# Add to .gitignore
echo "*.tif" >> .gitignore

# Commit the changes
git add .gitignore
git commit -m "Remove large files from git"
git push
```

---

## Best Practices

1. **Don't commit large files**: Use `.gitignore` for images, training data
2. **Write good commit messages**: Be descriptive about what you changed
3. **Commit often**: Small, focused commits are better than huge ones
4. **Use branches**: For new features, create a branch
5. **Add documentation**: Good README and comments help others (and future you!)
6. **Test before committing**: Make sure your code runs
7. **Use semantic versioning**: v1.0.0, v1.1.0, etc.

---

## Next Steps After Upload

1. **Add GitHub Actions**: Automate testing
2. **Enable GitHub Pages**: Create a documentation website
3. **Add Releases**: Tag versions (v1.0, v1.1, etc.)
4. **Write CONTRIBUTING.md**: Help others contribute
5. **Add examples/**: Showcase use cases
6. **Create Issues**: Track bugs and feature requests

---

## Need Help?

- GitHub Docs: https://docs.github.com/
- Git Tutorial: https://git-scm.com/docs/gittutorial
- GitHub Desktop: https://docs.github.com/en/desktop

Let me know if you run into any issues!
