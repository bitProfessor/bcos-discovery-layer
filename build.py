import json
import os

def build():
    with open('projects.json', 'r') as f:
        data = json.load(f)
    
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>BCOS Certified Projects</title>
        <style>
            body { font-family: sans-serif; background: #1a1a1a; color: #eee; padding: 2rem; }
            .project { background: #2a2a2a; border: 1px solid #444; border-radius: 8px; padding: 1.5rem; margin-bottom: 1rem; }
            .tier { display: inline-block; background: #0E8A16; color: white; padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.8rem; }
            .sha, .sbom { font-family: monospace; color: #888; font-size: 0.9rem; }
            a { color: #58a6ff; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>BCOS Discovery Layer</h1>
        <div id="projects">
    """
    
    for p in data['projects']:
        html += f"""
        <div class="project">
            <h2><a href="{p['url']}">{p['name']}</a> <span class="tier">{p['tier']}</span></h2>
            <p>{p['review_note']}</p>
            <div><strong>Repo:</strong> <a href="https://github.com/{p['github']}">{p['github']}</a></div>
            <div class="sha"><strong>Latest SHA:</strong> {p['latest_attested_sha']}</div>
            <div class="sbom"><strong>SBOM:</strong> {p['sbom_hash'][:16]}...</div>
        </div>
        """
        
    html += """
        </div>
    </body>
    </html>
    """
    
    if not os.path.exists('dist'):
        os.makedirs('dist')
    
    with open('dist/index.html', 'w') as f:
        f.write(html)
    print("Build successful: dist/index.html created.")

if __name__ == "__main__":
    build()
