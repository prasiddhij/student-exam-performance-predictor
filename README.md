# Student Exam Performance Predictor

An interactive, browser-based educational demo that explores how selected academic and study-habit indicators relate to an estimated examination score. Users can adjust weekly study hours, attendance, previous-semester CGPA, nightly sleep and extracurricular participation, then view an estimated score, a synthetic class-average comparison and brief study suggestions.

> **Important implementation note:** The currently published website is a standalone HTML/CSS/JavaScript demo. Its score is calculated with a transparent, illustrative JavaScript formula. The page explicitly states that it does **not** call a trained Random Forest model. Treat its output as a demonstration, not a validated prediction or an academic decision tool.

## Features

- Interactive controls for five student-profile inputs.
- Estimated score with pass / distinction status.
- Visual comparison against a deterministic synthetic class-average reference.
- Contextual study suggestions based on entered values.
- Responsive layout for desktop and mobile.
- Project copyright and terms pages.

## Technology

- HTML5 for page structure.
- CSS3 for layout, styling and responsive behaviour.
- Vanilla JavaScript for input handling, score estimation, chart bars and study suggestions.
- No frontend framework, package manager or external runtime dependency is required for the published demo.

## Run locally

The current published version is a static website. No Python environment or installation is required.

1. Clone the repository:

   ```bash
   git clone https://github.com/prasiddhij/student-exam-performance-predictor.git
   cd student-exam-performance-predictor
   ```

2. Open `index.html` in a browser.

   Alternatively, start a simple local HTTP server with Python:

   ```bash
   python -m http.server 8000
   ```

   Then visit [http://localhost:8000](http://localhost:8000).

## Repository contents

| File | Purpose |
| --- | --- |
| `index.html` | Main interactive predictor demo and its embedded CSS/JavaScript. |
| `student_exam_performance_predictor (1).html` | Additional standalone copy of the predictor demo. |
| `copyright.html` | Project copyright information. |
| `terms.html` | Terms of use. |
| `robots.txt` | Crawler directives. |
| `sitemap.xml` | Sitemap for the published site. |
| `googlece3c24f6532a9804.html` | Search-engine site-verification file. |

## Deployment

The repository is configured as a static website and can be published using GitHub Pages. The public site, when GitHub Pages is enabled for this repository, is:

[https://prasiddhij.github.io/student-exam-performance-predictor/](https://prasiddhij.github.io/student-exam-performance-predictor/)

## Model and data limitations

The live page currently uses a hand-written scoring approximation and a deterministic synthetic benchmark. The current repository tree does not contain a Python training script, a saved model artifact, a Streamlit application, or a dependency file for a Random Forest workflow. Consequently, the README does not describe those as runnable components.

For a genuine machine-learning deployment, add the training and inference source code, document the dataset and target definition, evaluate with held-out data and appropriate metrics, and connect the trained model to the interface. Any real student data should be handled with consent, minimisation and appropriate privacy safeguards.

## License and attribution

See [copyright.html](copyright.html) and [terms.html](terms.html) for the project's published notices. No open-source license is declared in this repository; do not assume that the code is available for unrestricted reuse.

---

Created by **Prasiddhi B**.
