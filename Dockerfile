# Step 1: Use a base image
FROM python:3.9

# Step 2: Set working directory
WORKDIR /app

# Step 3: Copy files
COPY . .

# Step 4: Install dependencies
RUN pip install -r requirements.txt

# Step 5: Run the app
CMD ["python", "app.py"]
