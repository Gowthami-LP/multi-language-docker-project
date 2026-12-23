# Multi-language Docker project: Java, Python FastAPI and React

This repository is a hands-on learning project for building single-stage and multi-stage Docker images for three different application types.

## Applications and URLs

| Application | Technology | Host URL | Container port |
|---|---|---|---:|
| Java API | Java 21 + Spring Boot + Maven | http://localhost:8081 | 8081 |
| Python API | Python 3.13 + FastAPI + Uvicorn | http://localhost:8000 | 8000 |
| Python Swagger | FastAPI OpenAPI UI | http://localhost:8000/docs | 8000 |
| React UI | React + Vite + Nginx | http://localhost:3000 | 80 |

Each API has `/` and `/health` endpoints.

## Prerequisites

- Windows 11 with PowerShell
- Docker Desktop running, preferably using Linux containers
- Git
- Optional for running applications outside Docker: JDK 21, Maven, Python 3.13, Node.js 24

Check tools:

```powershell
docker --version
docker compose version
git --version
docker info
```

## Step 1: Extract and open the project

Extract the ZIP. In PowerShell, change directory to the extracted root folder (the folder containing `docker-compose.yml`):

```powershell
cd C:\Users\YOUR_USERNAME\Downloads\multi-language-docker-project
Get-ChildItem
```

You should see `java-app`, `python-app`, `react-app`, and `docker-compose.yml`.

## Step 2: Understand the Dockerfile instructions

- `FROM`: selects a base image.
- `AS builder`: names a build stage.
- `WORKDIR`: sets the working directory inside the image.
- `COPY`: copies files from the build context or another stage.
- `RUN`: executes a command while the image is being built.
- `ENV`: sets environment variables.
- `USER`: selects the user used by later instructions and the container process.
- `EXPOSE`: documents the port the application listens on; it does not publish the port to the host.
- `CMD`: default command/arguments when the container starts.
- `ENTRYPOINT`: main executable for the container.
- `COPY --from=builder`: copies selected build output from an earlier stage into the final stage.

## Step 3: Build each multi-stage image separately

Run these commands from the project root:

```powershell
docker build -t multi-java-app:local ./java-app
docker build -t multi-python-app:local ./python-app
docker build -t multi-react-app:local ./react-app
```

List images:

```powershell
docker images
```

Inspect a Dockerfile's build stages:

```powershell
docker build --target builder -t multi-python-builder:local ./python-app
```

The builder target is for learning/debugging. It is not the normal runtime image.

## Step 4: Run each image separately

```powershell
docker run --rm -d --name java-demo -p 8081:8081 multi-java-app:local
docker run --rm -d --name python-demo -p 8000:8000 multi-python-app:local
docker run --rm -d --name react-demo -p 3000:80 multi-react-app:local
```

Test in a browser:
- Java: http://localhost:8081
- Java health: http://localhost:8081/health
- Python: http://localhost:8000
- Python Swagger: http://localhost:8000/docs
- Python health: http://localhost:8000/health
- React: http://localhost:3000

PowerShell API checks:

```powershell
Invoke-RestMethod http://localhost:8081
Invoke-RestMethod http://localhost:8000
Invoke-RestMethod http://localhost:8000/health
```

View logs:

```powershell
docker logs java-demo
docker logs python-demo
docker logs react-demo
```

Stop and remove individually:

```powershell
docker stop java-demo python-demo react-demo
```

## Step 5: Run all three with Docker Compose

First stop/remove individually started containers if they are still running:

```powershell
docker stop java-demo python-demo react-demo
```

Build and start all services:

```powershell
docker compose up --build -d
```

Check status:

```powershell
docker compose ps
```

Follow logs:

```powershell
docker compose logs -f
```

Stop containers but keep them:

```powershell
docker compose stop
```

Start them again:

```powershell
docker compose start
```

Stop and remove the Compose containers and network:

```powershell
docker compose down
```

Remove containers, network, and images built by Compose:

```powershell
docker compose down --rmi local
```

## Step 6: Compare single-stage and multi-stage Dockerfiles

Each application folder contains:
- `Dockerfile`: recommended multi-stage version used by Compose.
- `Dockerfile.single-stage`: learning comparison version.

Build single-stage images:

```powershell
docker build -f ./java-app/Dockerfile.single-stage -t multi-java-single:local ./java-app
docker build -f ./python-app/Dockerfile.single-stage -t multi-python-single:local ./python-app
docker build -f ./react-app/Dockerfile.single-stage -t multi-react-single:local ./react-app
```

Compare image sizes:

```powershell
docker images
```

A multi-stage image is often smaller because the final stage copies only runtime artifacts. Actual sizes depend on base images and dependencies; multi-stage does not guarantee every image is smaller.

### What each multi-stage build does

**Java**
1. Builder stage uses Maven and JDK 21.
2. Maven compiles the source and packages a JAR.
3. Runtime stage uses a JRE image.
4. Only the JAR is copied to the runtime stage.
5. The application starts with `java -jar`.

**Python**
1. Builder stage creates a virtual environment and installs requirements.
2. Runtime stage starts from the same Python base family.
3. The virtual environment and application source are copied.
4. The process runs as a non-root user.
5. Uvicorn starts FastAPI.

**React**
1. Builder stage uses Node.js and npm.
2. `npm run build` generates static files in `dist`.
3. Runtime stage uses Nginx.
4. Only `dist` and Nginx configuration are copied.
5. Nginx serves the static website on port 80.

## Step 7: Push source code to GitHub

Create an empty GitHub repository named `multi-language-docker-project`. Do not initialize it with a README if you want to use this local README as the first commit.

From the project root:

```powershell
git init
git add .
git status
git commit -m "Add Java Python and React Docker examples"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/multi-language-docker-project.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username. GitHub stores the source code and Dockerfiles; this command does not push container images to a registry.

## Step 8: Optional: publish images to Docker Hub

Create three repositories in Docker Hub, then sign in:

```powershell
docker login
```

Replace `YOUR_DOCKERHUB_USERNAME` below:

```powershell
docker tag multi-java-app:local YOUR_DOCKERHUB_USERNAME/multi-java-app:1.0
docker tag multi-python-app:local YOUR_DOCKERHUB_USERNAME/multi-python-app:1.0
docker tag multi-react-app:local YOUR_DOCKERHUB_USERNAME/multi-react-app:1.0

docker push YOUR_DOCKERHUB_USERNAME/multi-java-app:1.0
docker push YOUR_DOCKERHUB_USERNAME/multi-python-app:1.0
docker push YOUR_DOCKERHUB_USERNAME/multi-react-app:1.0
```

## Step 9: GitHub Actions

The included `.github/workflows/docker-build.yml` workflow builds all three Docker images on pushes and pull requests targeting `main`. It does not publish images. To publish, add Docker Hub credentials as GitHub Actions repository secrets and add a login/push step.

## Troubleshooting

**Docker daemon not running**
- Start Docker Desktop.
- Wait until it reports that the engine is running.
- Run `docker info`.

**Port already allocated**
- Check containers with `docker ps`.
- Stop the conflicting container or change the host-side port in `docker-compose.yml`.

**Build cache issue**
```powershell
docker compose build --no-cache
docker compose up -d
```

**Check application logs**
```powershell
docker compose logs java-app
docker compose logs python-app
docker compose logs react-app
```

**React page not loading**
- Check `docker compose ps`.
- Inspect `docker compose logs react-app`.
- Confirm host port 3000 is not already in use.

## Important learning notes

1. An image is a packaged, read-only template; a container is a running instance of an image.
2. A Dockerfile describes how to build an image.
3. A multi-stage Dockerfile uses multiple `FROM` instructions.
4. `COPY --from=builder` copies selected artifacts between stages.
5. `EXPOSE` is documentation; `-p` or Compose `ports` publishes a port.
6. `docker build` creates an image; `docker run` creates/starts a container.
7. GitHub stores source code. Docker Hub (or another registry) stores published images.
8. Docker Compose builds and runs multiple related containers from one configuration.
9. Build stages are not automatically running containers.
10. Use the multi-stage Dockerfiles for the normal project run; single-stage files are included for comparison.
