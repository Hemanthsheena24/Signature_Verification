# Frontend Dockerfile
FROM nginx:alpine

# Copy static files
COPY frontend/static /usr/share/nginx/html/static
COPY frontend/templates /usr/share/nginx/html/templates

# Copy nginx config if needed (optional)
# COPY nginx.conf /etc/nginx/nginx.conf

# Expose port
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]