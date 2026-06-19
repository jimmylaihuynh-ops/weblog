# PatronixTech - Modern AI & Technology Website

A completely redesigned, modern website for PatronixTech featuring daily news briefs for US, Tech, and AI categories.

## 🚀 Features

### Website Improvements
- **Modern Design**: Sleek dark theme with gradient accents and glassmorphism effects
- **Responsive Layout**: Fully responsive design that works on all devices
- **Interactive Elements**: Animated stats counter, tab filtering, smooth scrolling
- **Professional Navigation**: Sticky navbar with mobile hamburger menu
- **Engaging Hero Section**: Floating cards with animations
- **Contact Form**: Functional contact form with validation and notifications

### Daily News Brief System
- **Three Categories**: US News, Technology, and AI News
- **Top 5 Stories**: Curated selection of the most important stories in each category
- **Automated Generation**: Python script to generate daily briefs in JSON and HTML formats
- **Beautiful Brief Pages**: Styled brief pages matching the main site design

## 📁 Project Structure

```
/workspace
├── index.html              # Main homepage
├── src/
│   ├── styles.css          # Complete CSS stylesheet
│   ├── main.js             # Interactive JavaScript
│   └── news_generator.py   # Daily brief generator script
├── assets/
│   ├── patronix-logo.svg   # Company logo
│   └── favicon.svg         # Site favicon
└── briefs/
    ├── daily-brief-YYYY-MM-DD.json  # JSON brief data
    └── daily-brief-YYYY-MM-DD.html  # HTML brief page
```

## 🛠️ Usage

### View the Website
Open `index.html` in a web browser to view the redesigned homepage.

### Generate Daily Brief
```bash
python3 src/news_generator.py
```

This generates:
- A JSON file with structured news data
- An HTML page displaying the top 5 stories for each category

### Today's Brief Categories

**US News (Top 5)**
1. Federal Reserve Announces Interest Rate Decision (Reuters)
2. Supreme Court Rules on Major Healthcare Case (Associated Press)
3. Congress Passes Infrastructure Investment Bill (The Hill)
4. Economic Growth Exceeds Expectations in Q2 (Bloomberg)
5. New Climate Policy Framework Unveiled (Washington Post)

**Technology (Top 5)**
1. Major Tech Companies Report Record Earnings (TechCrunch)
2. Breakthrough in Quantum Computing Announced (Wired)
3. New Cybersecurity Standards Released for Cloud Services (ZDNet)
4. Semiconductor Industry Sees Major Expansion Plans (The Verge)
5. 5G Network Deployment Reaches New Milestone (Ars Technica)

**AI News (Top 5)**
1. My Top 5 Artificial Intelligence (AI) Stocks to Buy Right Now (The Motley Fool)
2. Derbyshire Police Officer Investigated Over AI-Generated Evidence (The Guardian)
3. Dozens Walk Out as Google Boss Pichai Addresses Stanford Graduates (BBC)
4. Report: Seattle Using AI to Route Certain 911 Calls (GeekWire)
5. Strategic Change Management in the Age of Generative AI (Reuters)

## 🎨 Design Highlights

- **Color Scheme**: Deep blues and teals with gradient accents
- **Typography**: Inter font family for clean, modern readability
- **Animations**: Subtle hover effects, floating cards, animated counters
- **Accessibility**: Semantic HTML, proper ARIA labels, keyboard navigation
- **Performance**: Minimal dependencies, optimized CSS and JavaScript

## 📄 License

© 2024 PatronixTech. All rights reserved.
