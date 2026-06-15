# ewout05-com

Personal portfolio website built with Flask, deployed on Google Cloud Run.

A small, single-service site presenting who I am and what I build. Styling is done
with [Tailwind CSS](https://tailwindcss.com/) (loaded from the CDN), and the pages are
rendered server-side with Jinja2 templates.

## Pages

| Route                  | Description                                              |
| ---------------------- | -------------------------------------------------------- |
| `/`                    | Home — hero, about, projects and contact sections        |
| `/about`               | About me                                                 |
| `/projects`            | Projects overview                                        |
| `/contact`             | Contact                                                  |
| `/code_design/<times>` | Generates `<times>` random "code-art" bars (just for fun)|

## Project structure

```
.
├── app.py            # Flask application and routes
├── Dockerfile        # Container image (python:3.9-slim, runs app.py on :8080)
├── requirements.txt  # Python dependencies (Flask, Werkzeug)
├── doc.bat           # Helper: manual Cloud Build submit (local convenience)
├── templates/        # Jinja2 HTML templates
└── static/           # CSS, JS and images
```

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

The app starts on <http://0.0.0.0:8080>.

### With Docker

```bash
docker build -t ewout05-com .
docker run -p 8080:8080 ewout05-com
```

Then open <http://localhost:8080>.

## Deployment

The app runs on **Google Cloud Run** (project `ewout05-apis`, region `europe-west1`).

Deployment is **continuous**: a Cloud Build trigger watches the GitHub repository and
rebuilds + deploys automatically on every push to `main`. The build uses the
`Dockerfile` at the repository root; the container listens on port `8080`, which Cloud
Run maps to HTTPS automatically.

### Manual build (optional)

`doc.bat` can be used to build and push an image to Artifact Registry by hand:

```bash
gcloud builds submit --tag europe-west1-docker.pkg.dev/ewout05-apis/ewout05-com/ewout05-com:latest
```
