# battery-model
Model of a battery charging and discharging to maximise profits.

## Prerequisites
The project uses [uv](https://docs.astral.sh/uv/getting-started/installation/) package and project manager.

## Running

### Locally

1. Install dependencies and set up the virtual environment.
```
uv sync
```

2. In the root directory, run using uv.
```
uv run battery-model
```

### Container

1. Build the image
```
podman build -t my-app:latest .
```

2. Create the container and run
```
podman run my-app
```
