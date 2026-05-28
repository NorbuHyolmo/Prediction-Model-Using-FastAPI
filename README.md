# Insurance Prediction API

A machine learning REST API built with FastAPI, serving a Random Forest
classification model to predict insurance outcomes. Includes a Streamlit
frontend and deployed on AWS EC2 via Docker.

**Tools:** Python | FastAPI | Scikit-Learn | Streamlit | Docker | AWS EC2

---

## Project Structure

- `app.py` — FastAPI application with prediction endpoint
- `frontend.py` — Streamlit frontend UI
- `city.py` — City data helper
- `schema/` — Pydantic request/response schemas
- `model/` — Trained Random Forest model
- `Dockerfile` — Container configuration

---

## Running the API

```bash
# Run with Docker
docker pull <your-dockerhub-image>
docker run -p 8000:8000 <your-dockerhub-image>

# Run locally
pip install -r requirements.txt
uvicorn app:app --reload
```

## Running the Frontend

```bash
streamlit run frontend.py
```

---

## Deployment

- Dockerized and pushed to DockerHub
- Deployed on AWS EC2
- EC2 instance temporarily shut down to avoid costs, deployable on demand