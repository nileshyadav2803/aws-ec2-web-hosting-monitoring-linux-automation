# Use the official Nginx image as the base image
FROM nginx:alpine

# Copy website files into Nginx's web directory
COPY index.html style.css /usr/share/nginx/html/
COPY screenshots/ /usr/share/nginx/html/screenshots/

# Expose port 80 for HTTP traffic
EXPOSE 80
