import json
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML, CSS

def generate_cv():
    print("Loading data...")
    with open('cv_data.json', 'r') as f:
        data = json.load(f)

    print("Loading template...")
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template.html')

    print("Rendering HTML...")
    rendered_html = template.render(data)

    print("Generating PDF...")
    # Combine the rendered HTML and the CSS file into a PDF
    HTML(string=rendered_html, base_url='.').write_pdf(
        'My_Professional_CV.pdf',
        stylesheets=[CSS('style.css')]
    )
    print("Done! Check your folder for My_Professional_CV.pdf")

if __name__ == "__main__":
    generate_cv()
