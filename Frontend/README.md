# Frontend

A Vue.js frontend for the microservices project.

## Development

```bash
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Building

```bash
npm run build
```

## Docker

Build the Docker image:

```bash
docker build -t microservices-frontend .
```

Run the container:

```bash
docker run -p 5173:5173 microservices-frontend
```
