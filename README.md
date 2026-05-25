# White Noise Generator

A simple white noise generator for baby sleep. Runs locally, no internet needed.

## Prerequisites

- [Devbox](https://www.jetify.com/devbox)

## Setup

```sh
devbox shell
devbox run install
```

## Usage

```sh
devbox run start
```

Press `Ctrl+C` to stop.

## Configuration

Edit `white_noise.py` to adjust:

- `VOLUME` - Volume level from 0.0 to 1.0 (default: 0.3)
- `SAMPLE_RATE` - Audio sample rate (default: 44100)
