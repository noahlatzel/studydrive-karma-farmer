# studydrive-karma-farmer

A small CLI that automates posting and upvoting answers on Studydrive to farm karma.

Important: The CLI logs in using your credentials and manages sessions automatically (no manual cookies/headers). Do not commit your secrets. Use the provided example config to prepare your own local configuration.

## Quick start
- Create a config file from the example: `cp example_config.json config.local.json` and fill in your email/password and course info.
- Install: `pip install -e .`
- Run: `farm_karma --config config.local.json --karma 1000`

## CLI usage
- `farm_karma --config <path> --karma <int> [--question-id <int>] [--variant] [--debug] [--timer]`
  - `--config`: Path to JSON with credentials and course info.
  - `--karma`: Amount of karma to farm (each loop ≈ 10 karma).
  - `--question-id`: Optional existing question ID; if omitted, a new question is created first.
  - `--variant`: Alternate strategy for rotating questions based on throughput.
  - `--debug`: Print HTTP responses and rates.
  - `--timer`: Print timing information per operation and overall.

## Config file
See `example_config.json` for the expected structure:

{
  "email": "you@example.com",
  "password": "your_password",
  "course_id": 123456,
  "question_text": "Hat noch jemand nächstes Semester die Technologievorlesung belegt?",
  "liker_email": "optional-other@example.com",
  "liker_password": "optional-other-password"
}

## Notes
- Do not share or commit your credentials.
- Studydrive endpoints may change; this tool mirrors the original project’s behavior and may break in the future.
- Please respect platform rules and rate limits. Use responsibly.