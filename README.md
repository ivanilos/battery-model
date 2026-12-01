# battery-model
Model of a battery charging and discharging to maximise profits given historical data of prices of energy. The model is online, that is, it works on data without knowing the future prices. It focuses on a single market with 30 min price windows. It considers loss during charges, discharges, battery health and max capacity loss. It ignores capex or fixed costs for the battery operation.

## Prerequisites
The project uses [uv](https://docs.astral.sh/uv/getting-started/installation/) package and project manager.

## Running

### Locally

1. At the root directory, install dependencies and set up the virtual environment:
```
uv sync
```

2. Run using uv:
```
uv run battery-model
```

### Container

1. At the root directory, build the image:
```
podman build -t my-app:latest .
```

2. Create the container and run:
```
podman run my-app
```

## Testing

1. At the root directory, run:
```
uv run pytest
```

### Strategy
The idea is to use a running weighted average (estimate) and buy when the price is below some standard deviations (estimated) from the average estimate. Selling follows the same logic but when it is higher than some standard deviations. The code uses hardcoded hyperparameters (ALPHA, DELTA) and their value was chosen by iterating on some possible values and getting those that yielded the best results (without relying on too much granularity of value changes for them).
