# 1. Use the unprivileged Nginx image
# This image is pre-configured to run as 'nginx' user (UID 101)
FROM nginxinc/nginx-unprivileged:alpine

# 2. Copy our static site
COPY index.html /usr/share/nginx/html/index.html

# 3. (Optional) Custom Nginx config would go here if we needed to change ports
# The unprivileged image defaults to listening on port 8080, not 80.
EXPOSE 8080