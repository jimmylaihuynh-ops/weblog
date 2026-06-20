#!/usr/bin/env python3
"""
PatronixTech Daily News Brief Generator

Generates daily news briefs for US, Tech, and AI categories.
Selects top 6 stories for each category.
"""

import json
from datetime import datetime
from pathlib import Path

# Sample news data (in production, this would fetch from real APIs)
NEWS_SOURCES = {
    'us': [
        {'title': 'Federal Reserve Announces Interest Rate Decision', 'source': 'Reuters'},
        {'title': 'Supreme Court Rules on Major Healthcare Case', 'source': 'Associated Press'},
        {'title': 'Congress Passes Infrastructure Investment Bill', 'source': 'The Hill'},
        {'title': 'Economic Growth Exceeds Expectations in Q2', 'source': 'Bloomberg'},
        {'title': 'New Climate Policy Framework Unveiled', 'source': 'Washington Post'},
        {'title': 'Presidential Approval Ratings Show Shift', 'source': 'CNN'},
        {'title': 'Major Trade Agreement Negotiations Progress', 'source': 'Wall Street Journal'},
    ],
    'tech': [
        {'title': 'Major Tech Companies Report Record Earnings', 'source': 'TechCrunch'},
        {'title': 'Breakthrough in Quantum Computing Announced', 'source': 'Wired'},
        {'title': 'New Cybersecurity Standards Released for Cloud Services', 'source': 'ZDNet'},
        {'title': 'Semiconductor Industry Sees Major Expansion Plans', 'source': 'The Verge'},
        {'title': '5G Network Deployment Reaches New Milestone', 'source': 'Ars Technica'},
        {'title': 'Electric Vehicle Sales Surge Globally', 'source': 'Electrek'},
        {'title': 'Social Media Platform Introduces New Features', 'source': 'Mashable'},
    ],
    'ai': [
        {'title': 'My Top 5 Artificial Intelligence (AI) Stocks to Buy Right Now', 'source': 'The Motley Fool'},
        {'title': 'Derbyshire Police Officer Investigated Over AI-Generated Evidence', 'source': 'The Guardian'},
        {'title': 'Dozens Walk Out as Google Boss Pichai Addresses Stanford Graduates', 'source': 'BBC'},
        {'title': 'Report: Seattle Using AI to Route Certain 911 Calls', 'source': 'GeekWire'},
        {'title': 'Strategic Change Management in the Age of Generative AI', 'source': 'Reuters'},
        {'title': 'New AI Model Achieves Human-Level Performance on Complex Tasks', 'source': 'MIT Technology Review'},
        {'title': 'AI Regulation Framework Proposed by International Coalition', 'source': 'Politico'},
    ]
}


def get_top_stories(category: str, count: int = 6) -> list:
    """Get top stories for a given category."""
    stories = NEWS_SOURCES.get(category, [])
    return stories[:count]


def generate_daily_brief(date: str = None) -> dict:
    """Generate a complete daily brief with all categories."""
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    brief = {
        'date': date,
        'generated_at': datetime.now().isoformat(),
        'categories': {}
    }
    
    for category in ['us', 'tech', 'ai']:
        brief['categories'][category] = {
            'name': category.upper(),
            'stories': get_top_stories(category)
        }
    
    return brief


def generate_html_brief(brief: dict) -> str:
    """Generate HTML page for a daily brief."""
    date_str = brief['date']
    
    us_stories = brief['categories']['us']['stories']
    tech_stories = brief['categories']['tech']['stories']
    ai_stories = brief['categories']['ai']['stories']
    
    def story_list_items(stories):
        items = []
        for i, story in enumerate(stories, 1):
            items.append(f'''
            <li>
                <div class="news-item">
                    <span class="news-number">{i}</span>
                    <div class="news-content">
                        <h4>{story['title']}</h4>
                        <p class="news-source">Source: {story['source']}</p>
                    </div>
                </div>
            </li>''')
        return '\n'.join(items)
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="PatronixTech Daily Brief for {date_str}">
    <title>Daily Brief - {date_str} | PatronixTech</title>
    <link rel="stylesheet" href="/src/styles.css">
    <style>
        .brief-page {{ padding: 40px 0; }}
        .brief-header {{ 
            text-align: center; 
            margin-bottom: 60px;
            padding: 40px;
            background: rgba(7, 15, 28, 0.9);
            border-radius: 24px;
            border: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .brief-date {{ 
            font-size: 1.2rem; 
            color: #74d4ff;
            text-transform: uppercase;
            letter-spacing: 0.15em;
            margin-bottom: 16px;
        }}
        .back-link {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            color: #74d4ff;
            font-weight: 600;
            margin-bottom: 24px;
        }}
        .back-link:hover {{ color: #fff; }}
    </style>
</head>
<body>
    <div class="page-shell">
        <div class="brief-page">
            <a href="/" class="back-link">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M19 12H5M12 19l-7-7 7-7"/>
                </svg>
                Back to Home
            </a>
            
            <header class="brief-header">
                <div class="brand-intro" style="justify-content: center; margin-bottom: 24px;">
                    <img class="brand-mark" src="/assets/patronix-logo.svg" alt="PatronixTech logo" style="width: 48px; height: 48px;">
                </div>
                <p class="brief-date">{datetime.strptime(date_str, '%Y-%m-%d').strftime('%B %d, %Y')}</p>
                <h1 style="font-size: clamp(2rem, 4vw, 3rem); margin: 16px 0;">Daily News Brief</h1>
                <p style="color: #c8d2e2; font-size: 1.1rem; max-width: 600px; margin: 0 auto;">
                    Curated top 6 stories from US News, Technology, and AI
                </p>
            </header>
            
            <div class="briefs-grid" style="margin-bottom: 60px;">
                <!-- US News -->
                <div class="brief-card" data-category="us">
                    <div class="brief-header">
                        <div class="category-badge us-badge">
                            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M3 21h18M5 21V7l8-4 8 4v14M8 21v-9a4 4 0 0 1 4-4v0a4 4 0 0 1 4 4v9"/>
                            </svg>
                            US News
                        </div>
                    </div>
                    <h3>Top 6 US Stories</h3>
                    <ol class="news-list">
                        {story_list_items(us_stories)}
                    </ol>
                </div>
                
                <!-- Technology -->
                <div class="brief-card featured" data-category="tech">
                    <div class="brief-header">
                        <div class="category-badge tech-badge">
                            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <rect x="4" y="4" width="16" height="16" rx="2" ry="2"/>
                                <rect x="9" y="9" width="6" height="6"/>
                                <line x1="9" y1="1" x2="9" y2="4"/>
                                <line x1="15" y1="1" x2="15" y2="4"/>
                                <line x1="9" y1="20" x2="9" y2="23"/>
                                <line x1="15" y1="20" x2="15" y2="23"/>
                                <line x1="20" y1="9" x2="23" y2="9"/>
                                <line x1="20" y1="14" x2="23" y2="14"/>
                                <line x1="1" y1="9" x2="4" y2="9"/>
                                <line x1="1" y1="14" x2="4" y2="14"/>
                            </svg>
                            Technology
                        </div>
                    </div>
                    <h3>Top 6 Tech Stories</h3>
                    <ol class="news-list">
                        {story_list_items(tech_stories)}
                    </ol>
                </div>
                
                <!-- AI News -->
                <div class="brief-card" data-category="ai">
                    <div class="brief-header">
                        <div class="category-badge ai-badge">
                            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M12 2a2 2 0 0 1 2 2c0 .74-.4 1.39-1 1.73V7h1a7 7 0 0 1 7 7h1a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-1v1a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-1H2a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1h1v-1a7 7 0 0 1 7-7h1V5.73c-.6-.34-1-.99-1-1.73a2 2 0 0 1 2-2z"/>
                                <path d="M9 12h.01"/>
                                <path d="M15 12h.01"/>
                                <path d="M10 16c.5.5 2 .5 2.5 0"/>
                            </svg>
                            AI News
                        </div>
                    </div>
                    <h3>Top 6 AI Stories</h3>
                    <ol class="news-list">
                        {story_list_items(ai_stories)}
                    </ol>
                </div>
            </div>
            
            <div class="brief-summary">
                <div class="summary-card">
                    <h3>Daily Brief Summary</h3>
                    <p>The day's stories point to continued momentum around AI deployment, infrastructure investment, and product adoption. Technology sectors show strong growth while regulatory frameworks continue to evolve.</p>
                    <p style="margin-top: 16px; color: #9eb0c8; font-size: 0.9rem;">
                        Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
                    </p>
                </div>
            </div>
        </div>
    </div>
    
    <script src="/src/main.js"></script>
</body>
</html>'''
    
    return html


def save_daily_brief(brief: dict, output_dir: str = 'briefs'):
    """Save daily brief as JSON and HTML files."""
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    date_str = brief['date']
    
    # Save JSON
    json_file = output_path / f"daily-brief-{date_str}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(brief, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved JSON brief: {json_file}")
    
    # Save HTML
    html_content = generate_html_brief(brief)
    html_file = output_path / f"daily-brief-{date_str}.html"
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"✓ Saved HTML brief: {html_file}")
    
    return json_file, html_file


def main():
    """Main function to generate today's daily brief."""
    print("🚀 PatronixTech Daily News Brief Generator")
    print("=" * 50)
    
    # Generate brief for today
    brief = generate_daily_brief()
    
    print(f"\n📅 Generating brief for: {brief['date']}")
    print("\nCategories:")
    for category, data in brief['categories'].items():
        print(f"  • {category.upper()}: {len(data['stories'])} stories")
        for story in data['stories']:
            print(f"    - {story['title']} ({story['source']})")
    
    # Save files
    print("\n💾 Saving files...")
    json_file, html_file = save_daily_brief(brief)
    
    print("\n✅ Daily brief generation complete!")
    print(f"\nView the brief at: /{html_file}")
    
    return brief


if __name__ == '__main__':
    main()
