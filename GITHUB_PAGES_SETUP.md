# 🚀 GitHub Pages Deployment Guide

## Overview
This guide will help you deploy the 1-Week Candlestick Comparison Dashboard to GitHub Pages, making it accessible via a public URL.

## Prerequisites
- A GitHub account (free account works fine)
- Git installed on your machine
- The project files are ready to commit

## Step-by-Step Instructions

### STEP 1: Create GitHub Repository (5 minutes)

1. Go to https://github.com/new
2. Fill in the details:
   - **Repository name:** `Trading_1_week_comparison`
   - **Description:** "1-Week Candlestick Comparison Dashboard"
   - **Public/Private:** Select **Public** (required for free GitHub Pages)
   - **Initialize repository:** Leave unchecked (we have our own .gitignore)
3. Click **Create repository**
4. You'll see a page with setup instructions - **copy the HTTPS URL** (looks like: `https://github.com/YOUR-USERNAME/Trading_1_week_comparison.git`)

### STEP 2: Push Code to GitHub (5 minutes)

Run these commands in your terminal from the project directory:

```bash
# Navigate to project directory (if not already there)
cd /Users/ralstonalmeida/Project/Trading_1_week_comparison

# Add all files to git
git add .

# Create initial commit
git commit -m "Initial commit: Add 1-week candlestick comparison dashboard"

# Add GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/Trading_1_week_comparison.git

# Rename branch to main (if needed)
git branch -M main

# Push code to GitHub
git push -u origin main
```

**Replace `YOUR-USERNAME`** with your actual GitHub username in the `git remote add origin` command.

### STEP 3: Enable GitHub Pages (2 minutes)

1. Go to your repository on GitHub
2. Click **Settings** (top right)
3. Scroll down to **Pages** section (left sidebar)
4. Under "Build and deployment":
   - **Source:** Select "Deploy from a branch"
   - **Branch:** Select `main`
   - **Folder:** Select `/ (root)`
5. Click **Save**
6. Wait 30 seconds - GitHub will show you the live URL: `https://YOUR-USERNAME.github.io/Trading_1_week_comparison/`

### STEP 4: Access Your Live Dashboard ✅

Your dashboard is now live at:
- **Default URL:** `https://YOUR-USERNAME.github.io/Trading_1_week_comparison/`
- **Direct URL:** `https://YOUR-USERNAME.github.io/Trading_1_week_comparison/dashboard.html`

Both URLs work because we created `index.html` as a redirect.

## What Gets Published?

**Published to GitHub Pages:**
- ✅ `dashboard.html` - Interactive candlestick dashboard
- ✅ `index.html` - Redirect to dashboard
- ✅ Python scripts (for reference)
- ✅ Configuration files

**Excluded (in .gitignore):**
- ❌ `__pycache__/` - Python cache
- ❌ `*.csv` - Raw data files
- ❌ `venv/` - Virtual environments

## Updating the Dashboard

When you make changes to the dashboard locally:

```bash
# Make your changes to dashboard.html or other files
# ...

# Stage changes
git add dashboard.html

# Commit changes
git commit -m "Update dashboard with new features"

# Push to GitHub
git push
```

Changes will be live within 30 seconds!

## Regenerating the Dashboard with New Data

To fetch fresh stock data and regenerate the dashboard:

```bash
# Run the main script to fetch latest data and regenerate dashboard.html
python3 main.py

# Commit and push the updated dashboard
git add dashboard.html
git commit -m "Update dashboard with latest stock data"
git push
```

## Troubleshooting

**Dashboard not loading?**
- Wait 2-3 minutes after enabling GitHub Pages
- Check that Settings → Pages shows "Your site is live at..."
- Try accessing the URL in an incognito/private window

**Changes not showing?**
- Clear your browser cache (Ctrl+Shift+Delete or Cmd+Shift+Delete)
- GitHub Pages updates within 30 seconds, but browser cache might be older

**GitHub Pages not enabled?**
- Make sure repository is **Public** (not Private)
- Check Settings → Pages to see if it's configured

## Features of Your Live Dashboard

✨ **Interactive Candlestick Charts** - Visual price range comparison
📇 **Card View** - Individual company cards with full details
📋 **Table View** - Clean chart-only view for quick scanning
📱 **Responsive Design** - Works on desktop, tablet, and mobile
🔄 **View Toggle** - Switch between card and table views instantly

## Share Your Dashboard!

Share the live URL with others:
- Email: Send them `https://YOUR-USERNAME.github.io/Trading_1_week_comparison/`
- Social Media: Post the link
- Reports: Embed the link in documentation

## Need Help?

For GitHub Pages issues, see: https://docs.github.com/en/pages
For Git commands, see: https://git-scm.com/doc

---

**Happy charting! 📊**
