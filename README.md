# FeedWatch
A small program that periodically checks RSS feeds and uses Mistral AI 7B to look for a user-defined topic.

When something is detected, it gets 

Must have a `docker compose` available to run the local AI, which uses approx. 4GB RAM.

## Installation and usage
1. Installation: `pip -m venv .venv && pip source .venv/bin/activate && pip install -r requirements.txt`
2. Edit or add a config `.json` file (see below)
3. `docker compose up`
4. `python feed_watch [--config FILE]`
    - Optionally provide an alternative configuration `.json` file
    - Default is `config.json`

OR (instead of 3 & 4): `./run_feed_watch`

## Configuration
Create a `config.json` file with fields like in `feed_watch/config/`:
```json
{
    "topic": "[Topic you want to look for]",
    "wait": [Time in minuts],
    "feeds": [
        "[List of RSS feed URLs]",
        ...
    ]
}
```