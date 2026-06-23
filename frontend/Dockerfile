FROM node:20-slim
WORKDIR /app
COPY package.json ./
RUN npm install
COPY index.html ./
COPY src ./src
COPY tsconfig.json ./
EXPOSE 5173
CMD ["npm", "run", "dev"]
