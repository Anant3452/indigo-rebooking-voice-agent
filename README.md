# IndiGo flight rebooking voice agent

An outbound voice agent on Bolna. It calls a passenger whose flight is cancelled, verifies them, offers new flights, then rebooks or refunds after a clear yes.

Case study for Mesa School, with mock API and data. Not affiliated with or endorsed by IndiGo.

## Components map
```mermaid
flowchart LR
  P[Passenger<br/>phone or web call] <--> B[Bolna]
  B --> STT[Speech to text<br/>Deepgram nova-3<br/>backup: Sarvam saaras:v4]
  STT --> LLM[LLM<br/>gpt-4.1-mini<br/>backup: Azure gpt-4.1-mini]
  LLM --> TTS[Text to speech<br/>Sarvam bulbul:v3<br/>backup: ElevenLabs]
  TTS --> B
  LLM -->|get_booking<br/>get_alternative_flights<br/>rebook_flight<br/>refund_booking| API[Mesa Sandbox API]
  LLM -->|transfer_call| H[Human agent]
```

## What is where
| Path | What |
|---|---|
| [agent/prompt.md](agent/prompt.md) | System prompt |
| [agent/config.json](agent/config.json) | Models, voice and call settings |
| [agent/tools/](agent/tools/) | One JSON file per tool |
| [tests/eval-set.md](tests/eval-set.md), [tests/test-log.md](tests/test-log.md) | Test cases and results |
| [docs/index.html](docs/index.html) | Pitch deck |
| [docs/one-pager.md](docs/one-pager.md), [docs/business-case.md](docs/business-case.md) | One-page note and workings |

## Set up
Needs Python 3 only, no packages.
1. Copy `.env.example` to `.env` and fill it in. `.env` is git-ignored.
2. `python3 scripts/check_api.py` checks the sandbox.
3. `python3 scripts/deploy.py` creates the agent and saves its ID to `.env`. Run it again to update the agent.
4. `python3 scripts/calls.py` shows recent transcripts, tool calls, and median and worst latency.

## Design choices
- **Low temperature, small model:** short replies and predictable tool use matter more than creativity here.
- **Deepgram for listening:** we started with Sarvam, but it missed or garbled spelled PNRs in three voice calls and sometimes returned Hindi words. Deepgram got the PNR right in every call after the switch. Sarvam is still the voice.
- **The API validates PNRs, not the model:** models are poor at counting characters.
- **Writes are never retried:** a failed rebooking or refund goes to a human, so nothing happens twice.
- **A backup for each provider:** set through Bolna's `fallbacks`.
