# Multi-language Docker Project: Java, Python FastAPI and React

## 1. Project Overview

This repository is a hands-on learning project focused on containerizing three different application types using Docker.

The project demonstrates:

- Single-stage Docker builds.
- Multi-stage Docker builds.
- Docker image optimization.
- Docker containerization.
- Docker Compose for multiple applications.
- Docker security best practices.
- Docker image vulnerability scanning using Trivy.
- GitHub version control.
- GitHub Actions CI pipeline.
- Optional Docker Hub image publishing.

The project contains three applications:

1. Java Spring Boot API.
2. Python FastAPI application.
3. React frontend application.

The main objective is to understand how Docker works with different programming languages and how to build, run, optimize, and secure Docker images.

---

## 2. Applications and URLs

| Application | Technology | Host URL | Container Port |
|---|---|---|---:|
| Java API | Java 21 + Spring Boot + Maven | http://localhost:8081 | 8081 |
| Python API | Python 3.13 + FastAPI + Uvicorn | http://localhost:8000 | 8000 |
| Python Swagger | FastAPI OpenAPI UI | http://localhost:8000/docs | 8000 |
| React UI | React + Vite + Nginx | http://localhost:3000 | 80 |

Each API provides:

- `/` - Application welcome endpoint.
- `/health` - Application health endpoint.

---

## 3. Project Folder Structure

```text
multi-language-docker-project/
│
├── java-app/
│   ├── src/
│   ├── pom.xml
│   ├── Dockerfile
│   ├── Dockerfile.single-stage
│   └── .dockerignore
│
├── python-app/
│   ├── app/
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── Dockerfile.single-stage
│   └── .dockerignore
│
├── react-app/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── nginx.conf
│   ├── Dockerfile
│   ├── Dockerfile.single-stage
│   └── .dockerignore
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── docker-compose.yml
└── README.md
```

---

## 4. Prerequisites

The following tools are required:

- Windows 11 with PowerShell.
- Docker Desktop.
- Docker Engine using Linux containers.
- Git.
- GitHub account.

Optional tools for running applications outside Docker:

- JDK 21.
- Maven.
- Python 3.13.
- Node.js 24.
- Trivy.

### Verify installed tools

Run the following commands in PowerShell:

```powershell
docker --version
docker compose version
git --version
docker info
```

If you want to use Trivy:

```powershell
trivy --version
```

Make sure Docker Desktop is running before executing Docker commands.

---

## 5. Understand Dockerfile Instructions

| Instruction | Purpose |
|---|---|
| FROM | Selects the base image. |
| AS | Assigns a name to a build stage. |
| WORKDIR | Sets the working directory inside the image. |
| COPY | Copies files into the image or between stages. |
| RUN | Executes commands during image building. |
| ENV | Sets environment variables. |
| USER | Specifies the user used by subsequent instructions and the container process. |
| EXPOSE | Documents the container port. |
| CMD | Specifies the default command when the container starts. |
| ENTRYPOINT | Defines the main executable for the container. |
| COPY --from | Copies files from another build stage. |

### Important Docker concepts

- Dockerfile: Instructions for building an image.
- Docker image: A packaged, read-only template.
- Docker container: A running instance of an image.
- Docker Compose: A tool for defining and running multiple containers.
- Docker registry: A service for storing and distributing Docker images.

---

## 6. Build Multi-stage Docker Images

Each application has a multi-stage Dockerfile.

Run these commands from the project root directory.

### Build Java image

```powershell
docker build -t multi-java-app:local ./java-app
```

### Build Python image

```powershell
docker build -t multi-python-app:local ./python-app
```

### Build React image

```powershell
docker build -t multi-react-app:local ./react-app
```

### List Docker images

```powershell
docker images
```

The output should contain:

```text
multi-java-app
multi-python-app
multi-react-app
```

### Inspect the builder stage

For example, to build the Python builder stage:

```powershell
docker build --target builder -t multi-python-builder:local ./python-app
```

The builder stage is useful for learning and debugging. It is not the normal runtime image.

Note: The `builder` target must match the actual stage name in the Dockerfile.

---

## 7. Run Each Application Separately

After successfully building the images, run each container individually.

### Java application

```powershell
docker run -d --name java-demo -p 8081:8081 multi-java-app:local
```

### Python application

```powershell
docker run -d --name python-demo -p 8000:8000 multi-python-app:local
```

### React application

```powershell
docker run -d --name react-demo -p 3000:80 multi-react-app:local
```

### Test applications in a browser

**Java**

- http://localhost:8081
- http://localhost:8081/health

**Python**

- http://localhost:8000
- http://localhost:8000/docs
- http://localhost:8000/health

**React**

- http://localhost:3000

### Test APIs using PowerShell

```powershell
Invoke-RestMethod http://localhost:8081
Invoke-RestMethod http://localhost:8081/health

Invoke-RestMethod http://localhost:8000
Invoke-RestMethod http://localhost:8000/health
```

### View container logs

```powershell
docker logs java-demo
docker logs python-demo
docker logs react-demo
```

### List running containers

```powershell
docker ps
```

### Stop individual containers

```powershell
docker stop java-demo python-demo react-demo
```

### Remove individual containers

```powershell
docker rm java-demo python-demo react-demo
```

Note: If the containers were started using `docker run --rm`, Docker automatically removes them after they stop. The commands above assume they were started without `--rm`.

---

## 8. Run All Applications Using Docker Compose

Docker Compose allows us to build and run all three applications using a single configuration file.

The `docker-compose.yml` file contains three services:

- java-app
- python-app
- react-app

### Docker Compose configuration

```yaml
services:
  java-app:
    build:
      context: ./java-app
      dockerfile: Dockerfile
    image: multi-java-app:local
    ports:
      - "8081:8081"
    restart: unless-stopped

  python-app:
    build:
      context: ./python-app
      dockerfile: Dockerfile
    image: multi-python-app:local
    ports:
      - "8000:8000"
    restart: unless-stopped

  react-app:
    build:
      context: ./react-app
      dockerfile: Dockerfile
    image: multi-react-app:local
    ports:
      - "3000:80"
    restart: unless-stopped
```

### Validate Compose configuration

```powershell
docker compose config
```

### Build and start all applications

```powershell
docker compose up --build -d
```

### Check running services

```powershell
docker compose ps
```

### View logs

```powershell
docker compose logs -f
```

### View individual application logs

```powershell
docker compose logs java-app
docker compose logs python-app
docker compose logs react-app
```

### Stop containers

```powershell
docker compose stop
```

### Start containers again

```powershell
docker compose start
```

### Stop and remove containers and network

```powershell
docker compose down
```

### Remove containers, network and Compose-built images

```powershell
docker compose down --rmi local
```

---

## 9. Single-stage vs Multi-stage Dockerfiles

Each application contains two Dockerfiles:

- `Dockerfile` - Multi-stage Dockerfile.
- `Dockerfile.single-stage` - Single-stage Dockerfile.

### What is a single-stage Dockerfile?

A single-stage Dockerfile uses one `FROM` instruction.

It performs all operations in the same image:

1. Selects the base image.
2. Installs dependencies.
3. Copies application source code.
4. Builds the application if required.
5. Starts the application.

Build single-stage images:

```powershell
docker build -f ./java-app/Dockerfile.single-stage -t multi-java-single:local ./java-app

docker build -f ./python-app/Dockerfile.single-stage -t multi-python-single:local ./python-app

docker build -f ./react-app/Dockerfile.single-stage -t multi-react-single:local ./react-app
```

### What is a multi-stage Dockerfile?

A multi-stage Dockerfile uses multiple `FROM` instructions.

It separates the build environment from the runtime environment.

Advantages:

- Keeps unnecessary build tools out of the final image.
- Can reduce image size.
- Reduces the runtime software footprint.
- Helps improve image security.
- Separates application compilation from execution.

### Java multi-stage build

1. Builder stage uses Maven and JDK 21.
2. Maven compiles the source code.
3. Maven generates an executable JAR.
4. Runtime stage uses a Java runtime image.
5. Only the generated JAR is copied into the runtime image.
6. The application starts using `java -jar`.

### Python multi-stage build

1. Builder stage uses Python 3.13.
2. Creates a virtual environment.
3. Installs application dependencies.
4. Runtime stage uses a compatible Python base image.
5. Copies the virtual environment and application source code.
6. Runs the application as a non-root user.
7. Starts FastAPI using Uvicorn.

### React multi-stage build

1. Builder stage uses Node.js.
2. Installs npm dependencies.
3. Builds the React application.
4. Generates static files in the `dist` directory.
5. Runtime stage uses Nginx.
6. Copies only the generated static files and Nginx configuration.
7. Nginx serves the frontend on port 80.

### Compare image sizes

```powershell
docker images
```

Multi-stage images are often smaller because build tools are excluded from the final runtime image. However, smaller size is not guaranteed; it depends on base images and application dependencies.

---

## 10. Docker Security Best Practices

Docker security helps reduce unnecessary software, vulnerabilities, and risks inside containers.

Recommended practices:

1. Use official and trusted base images.
2. Prefer lightweight base images where compatible.
3. Use multi-stage builds.
4. Run applications as non-root users.
5. Never hardcode passwords or API keys in Dockerfiles.
6. Use `.dockerignore` to exclude unnecessary files.
7. Avoid installing unnecessary packages in runtime images.
8. Keep base images and dependencies updated.
9. Scan images for vulnerabilities using Trivy.
10. Use specific image tags instead of relying on `latest`.
11. Use read-only filesystems where application requirements allow.
12. Avoid running containers with unnecessary privileges.

### Example `.dockerignore`

Create an appropriate `.dockerignore` file inside each application folder.

**Python example:**

```dockerignore
.venv/
__pycache__/
*.pyc
.git/
.env
.pytest_cache/
```

**Java example:**

```dockerignore
.git/
target/
.idea/
*.iml
.env
```

**React example:**

```dockerignore
node_modules/
dist/
.git/
.env
.env.local
```

The exact exclusions should match the files required during your Docker build.

---

## 11. Docker Image Inspection and Vulnerability Scanning

### Inspect image details

```powershell
docker image inspect multi-java-app:local
docker image inspect multi-python-app:local
docker image inspect multi-react-app:local
```

### Check image history

```powershell
docker history multi-java-app:local
docker history multi-python-app:local
docker history multi-react-app:local
```

### Compare image sizes

```powershell
docker images
```

### Scan images using Trivy

Make sure Trivy is installed.

```powershell
trivy image multi-java-app:local

trivy image multi-python-app:local

trivy image multi-react-app:local
```

### Scan only HIGH and CRITICAL vulnerabilities

```powershell
trivy image --severity HIGH,CRITICAL multi-java-app:local

trivy image --severity HIGH,CRITICAL multi-python-app:local

trivy image --severity HIGH,CRITICAL multi-react-app:local
```

### Generate a JSON security report

```powershell
trivy image --format json --output java-report.json multi-java-app:local

trivy image --format json --output python-report.json multi-python-app:local

trivy image --format json --output react-report.json multi-react-app:local
```

Trivy checks container images for known vulnerabilities. A scan result should be reviewed and addressed rather than assuming that every reported vulnerability is exploitable.

---

## 12. Docker Container Management Commands

Useful commands for managing Docker containers and images.

### List running containers

```powershell
docker ps
```

### List all containers

```powershell
docker ps -a
```

### List images

```powershell
docker images
```

### View container logs

```powershell
docker logs <container-name>
```

### Follow container logs

```powershell
docker logs -f <container-name>
```

### Inspect a container

```powershell
docker inspect <container-name>
```

### Execute a command inside a running container

```powershell
docker exec -it <container-name> sh
```

### Remove stopped containers

```powershell
docker container prune
```

### Remove unused images

```powershell
docker image prune
```

Note: Prune commands remove unused Docker resources. Review what will be deleted before confirming.

---

## 13. Push Source Code to GitHub

GitHub stores application source code, Dockerfiles, Compose configuration, documentation, and GitHub Actions workflows.

### Initialize Git

```powershell
git init
```

### Add all project files

```powershell
git add .
```

### Check staged files

```powershell
git status
```

### Commit changes

```powershell
git commit -m "Add Java Python and React Docker examples"
```

### Set the main branch

```powershell
git branch -M main
```

### Add GitHub remote

Replace `YOUR_USERNAME` with your GitHub username.

```powershell
git remote add origin https://github.com/YOUR_USERNAME/multi-language-docker-project.git
```

### Push to GitHub

```powershell
git push -u origin main
```

GitHub stores source code and project configuration. This does not automatically publish Docker images to Docker Hub.

---

## 14. GitHub Actions CI Pipeline

This project includes a GitHub Actions workflow:

```text
.github/
└── workflows/
    └── docker-build.yml
```

### CI Pipeline Workflow

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions Trigger
    |
    v
Checkout Source Code
    |
    v
Set Up Docker Buildx
    |
    v
Build Java Docker Image
    |
    v
Build Python Docker Image
    |
    v
Build React Docker Image
    |
    v
Build Status
```

### Pipeline stages

**1. GitHub Actions Trigger**

The workflow runs when code is pushed or a pull request targets the `main` branch.

**2. Checkout Source Code**

Downloads the repository source code into the GitHub Actions runner.

**3. Set Up Docker Buildx**

Prepares Docker Buildx for advanced image-building functionality.

**4. Build Java Image**

Builds the Java application Docker image.

**5. Build Python Image**

Builds the Python FastAPI Docker image.

**6. Build React Image**

Builds the React frontend Docker image.

**7. Build Status**

Reports whether the image builds succeeded or failed.

### Important

The current GitHub Actions workflow performs Docker image build validation.

It does not automatically:

- Push images to Docker Hub.
- Deploy applications.
- Run Trivy security scans unless configured.
- Start the application containers.

### CI vs CD

| CI | CD |
|---|---|
| Continuous Integration | Continuous Delivery / Deployment |
| Validates source changes | Publishes or deploys validated applications |
| Builds Docker images | Pushes images to a registry or deploys them |
| Runs automatically on code changes | Runs after configured validation and approval stages |

---

## 15. Optional: Publish Images to Docker Hub

Docker Hub is a container registry used to store and distribute Docker images.

### Step 1: Create Docker Hub repositories

Create three repositories:

- `multi-java-app`
- `multi-python-app`
- `multi-react-app`

### Step 2: Log in to Docker Hub

```powershell
docker login
```

### Step 3: Tag images

Replace `YOUR_DOCKERHUB_USERNAME` with your Docker Hub username.

```powershell
docker tag multi-java-app:local YOUR_DOCKERHUB_USERNAME/multi-java-app:1.0

docker tag multi-python-app:local YOUR_DOCKERHUB_USERNAME/multi-python-app:1.0

docker tag multi-react-app:local YOUR_DOCKERHUB_USERNAME/multi-react-app:1.0
```

### Step 4: Push images

```powers