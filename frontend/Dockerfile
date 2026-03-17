FROM node:20-slim

WORKDIR /app

# Copy package files
COPY package*.json ./

# Clean install dependencies
RUN npm install

# Copy everything else
COPY . .

EXPOSE 5173

# Use 'npx' to ensure it finds the local vite binary
CMD ["npx", "vite", "--host", "0.0.0.0"]
