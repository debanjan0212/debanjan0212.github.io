# Meridian

**An AI trip planner.** Explore by season, pick places, get flights, stays and transport priced, rearrange the route,
check visa rules, then book on each provider's own site. Web and installable mobile web.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/meridian){ .md-button }
![ci](https://github.com/debanjan0212/meridian/actions/workflows/ci.yml/badge.svg)

| Part | Uses |
|---|---|
| Screens | Vite, React, React Router |
| Login and saved trips | Supabase |
| Ideas, legs, concierge | Netlify Functions on the Gemini free tier |
| Flights, hotels, photos, payments | Ignav, liteAPI, Unsplash, Cashfree |

Rules the code enforces: every call that costs money needs a signed-in user, is rate limited and cached; prices come
only from the server; visa rules come only from a hand-checked table, never an AI guess.

## Run it

```bash
npm install
cp .env.example .env     # fill in values
npx netlify dev          # the site and the functions together
npm run check && npm test && npm run build
```

Deploying needs a Supabase project and a Netlify site; the six steps are in the
[README](https://github.com/debanjan0212/meridian#set-up-once). Start with `PAYMENTS_MODE=off`, or `sandbox` for
Cashfree test payments. Use `live` only after its go-live checklist is done.
