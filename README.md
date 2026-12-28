# hillcountrycontractortx

## Voice and chat widget

The public pages no longer include a Retell API key. Chat and browser calls go through `/api/retell`, which reads `RETELL_API_KEY` from the Vercel project environment. Also set `RETELL_CHAT_AGENT_ID`, `RETELL_VOICE_AGENT_ID`, and `RETELL_ALLOWED_HOSTS` as listed in `.env.example`.
