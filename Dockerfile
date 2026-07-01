# Step 1: Use an official lightweight Python image
FROM python:3.10-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Install Flask directly inside the container
RUN pip install flask

# Step 4: Copy all our local files into the container's /app directory
COPY . .

# Step 5: Inform Docker that the container listens on port 5000
EXPOSE 5000

# Step 6: Command to run the application
CMD ["python", "app.py"]