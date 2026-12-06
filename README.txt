VP-Week08 Assignment: Dockerize a Web Application

Files:
- app.py: Simple Python Flask web application
- requirements.txt: Python dependency
- Dockerfile: Multi-stage Docker build
- .dockerignore: Files excluded from the Docker build context

Follow these steps on Windows:

1. Install Docker Desktop:
   https://www.docker.com/products/docker-desktop/

2. Open Docker Desktop and wait until it says Docker is running.

3. Open PowerShell in this project folder.

4. Verify Docker:
   docker --version

5. Build the image:
   docker build -t vp-week08-webapp:1.0 .

6. Run the container:
   docker run -d --name vp-week08-container -p 5000:5000 vp-week08-webapp:1.0

7. Open this address in your browser:
   http://localhost:5000

8. Check the running container:
   docker ps

9. To stop and remove it after testing:
   docker stop vp-week08-container
   docker rm vp-week08-container

Optional: Push to Docker Hub
1. Create a Docker Hub account: https://hub.docker.com/
2. Sign in:
   docker login
3. Tag the image (replace YOUR_DOCKERHUB_USERNAME):
   docker tag vp-week08-webapp:1.0 YOUR_DOCKERHUB_USERNAME/vp-week08-webapp:1.0
4. Push:
   docker push YOUR_DOCKERHUB_USERNAME/vp-week08-webapp:1.0

Screenshots to capture:
1. PowerShell showing docker --version
2. PowerShell showing docker ps with vp-week08-container running
3. Browser showing http://localhost:5000 and the success page

Note:
This Dockerfile uses two stages. The builder stage installs dependencies.
The runtime stage copies only the installed dependencies and application code,
which avoids carrying build-stage files into the final image.
