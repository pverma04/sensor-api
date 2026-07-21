#use official lightweight python image as the base image
FROM python:3.11-slim

#set the working directory in the container
WORKDIR /app

#copy dependencies files first, install dependencies, and then copy the rest of the application code
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

#expose the port the app runs on
EXPOSE 5000

#command to run the application
CMD ["python3", "app.py"]