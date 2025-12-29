# 1. Use a specific, slim tag (Smaller attack surface)
# Avoid "latest". Use specific version numbers for reproducibility.
FROM python:3.9-slim

# 2. Set the working directory
WORKDIR /app

# 3. Create a non-root user and group
# -u 10001: Fixed UID (good for PSP/Security Policies)
# --disabled-password: No need for login capability
RUN addgroup --gid 10001 appgroup && \
    adduser --uid 10001 --gid 10001 --disabled-password --gecos "" appuser

# 4. Copy requirements first (Caching layer)
COPY requirements.txt .

# 5. Install dependencies
# --no-cache-dir: Keeps the image small
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the application code
COPY . .

# 7. Change ownership of the files to the new user
RUN chown -R appuser:appgroup /app

# 8. Switch to the non-root user
# CRITICAL: All commands after this run as "appuser", not root!
USER 10001

# 9. Expose the port (Informational)
EXPOSE 5000

# 10. Run the application
CMD ["python", "app.py"]