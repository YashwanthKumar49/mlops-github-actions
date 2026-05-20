A beginner-friendly end-to-end MLOps project demonstrating how to build, containerize, and deploy a Machine Learning inference application using Docker, GitHub Actions, and Azure VM.

Project Overview:

This project showcases a simple ML inference API built using Flask and Scikit-learn.

The application:

->trains a basic regression model
->serves predictions through REST APIs
->runs inside Docker containers
->automatically deploys using GitHub Actions CI/CD


Architecture:
Developer Pushes Code
        ↓
GitHub Actions Triggered
        ↓
Build Docker Image
        ↓
Push Image To DockerHub
        ↓
SSH Into Azure VM
        ↓
Pull Latest Docker Image
        ↓
Deploy Updated Container



Features:
ML model training using Scikit-learn
REST API for predictions
Dockerized deployment
GitHub Actions automated CI/CD pipeline
Azure VM deployment
Automated container replacement strategy
Infrastructure automation workflow


Project Structure:
mlops-github-actions/
│
├── app.py
├── train_model.py
├── requirements.txt
├── Dockerfile
├── .gitignore
│
├── model/
│   └── model.pkl
│
└── .github/
    └── workflows/
        └── deploy.yml


Machine Learning Workflow
Model Training

The model is trained using Scikit-learn Linear Regression.

X = [[1], [2], [3], [4], [5]]
y = [100, 200, 300, 400, 500]

The trained model is saved as:

model/model.pkl


API Endpoints::
Health Check:
GET /

Response:

ML App Running!

Prediction Endpoint
POST /predict

Request:

{
  "value": 20
}

Response:

{
  "prediction": 2000.0
}


Docker Commands:
Build Docker Image
docker build -t mlops-flask-app .

Run Container
docker run -d -p 5000:5000 --name ml-container mlops-flask-app

View Running Containers
docker ps


GitHub Actions CI/CD Pipeline:

The pipeline automatically:

builds Docker image
pushes image to DockerHub
connects to Azure VM using SSH
deploys latest container

Workflow file:

.github/workflows/deploy.yml
GitHub Secrets Used

The following repository secrets are configured:

Secret Name	Purpose
DOCKER_USERNAME	DockerHub username
DOCKER_PASSWORD	DockerHub access token
VM_HOST	Azure VM public IP
VM_USERNAME	Azure VM username
SSH_PRIVATE_KEY	SSH authentication for deployment


Deployment Workflow
Git Push
   ↓
GitHub Actions
   ↓
Docker Build
   ↓
DockerHub Push
   ↓
Azure VM Deployment


Learning Outcomes:
This project helped in understanding:
MLOps fundamentals
Docker containerization
GitHub Actions CI/CD
ML model serving
Azure VM deployment
Infrastructure automation
Container lifecycle management
Automated deployments
Future Improvements

Potential enhancements:

FastAPI integration
Gunicorn + Nginx setup
Kubernetes deployment
Helm charts
MLflow integration
Monitoring with Prometheus & Grafana
Model versioning
GitOps with ArgoCD
