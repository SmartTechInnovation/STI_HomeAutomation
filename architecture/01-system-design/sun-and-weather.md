# STIx Automation — Sun and Weather

- **Document status:** CONFIRMED by the owner on 2026-12-26: sunrise, sunset and weather are blocks built into Core (legacy blocks) with the cards that they need. Details are PROPOSED.
- **Requirement:** FR-053
- **Outside sources** were read on 2026-12-26.

## 1. Two Blocks

Sun and weather are separate, because the sun needs no internet.

| Block | Outputs | Works Without Internet |
| --- | --- | --- |
| **Sun** | Day or night, sunrise, sunset, dawn, dusk, height and direction of the sun | Yes, calculated from place and time |
| **Weather** | Temperature, rain, wind, clouds, now and as a forecast | Only the last forecast, until it is too old |

- The place is in the project settings: `Latitude` and `Longitude` beside `Timezone`. Studio lets the installer select it on a map or enter it.
- `Offset` moves sunrise and sunset, for example 20 minutes after sunset for garden lights.
- The Sun block needs the correct time. If the controller does not have it after a power cut, the outputs are marked "!".
- A forecast that is too old is marked "!" as well. The program must not use a forecast for safety: a wind sensor protects awnings, not the internet.

## 2. Cards

Both use the ordinary way, a picture and a script. The Sun card shows the arc of the sun with the hours of light. The Weather card shows the current weather, and its details show the coming hours and days.

## 3. Where the Weather Comes From

| Source | Terms | Conclusion |
| --- | --- | --- |
| **[MET Norway](https://api.met.no/doc/TermsOfService)** | [Open licences](https://docs.api.met.no/doc/License) with credit to the institute; below 20 requests a second in total; answers must be reused until they expire | Proposed first source |
| **[Open-Meteo](https://open-meteo.com/en/terms)** | The free service is only for non-commercial use | Possible with a paid plan |
| **Own weather station** | None | A device in the hardware tree; it can feed the same program |

The source name must be visible in the card. When STIx Cloud exists, it asks the source once for each area and passes the answer to the controllers. This keeps the total below the limit, and the source does not see the single houses. Until then each controller asks directly, with a rounded position.

## 4. Acceptance

- Sunrise and sunset differ by no more than 2 minutes from a published table, for four days in the year and three places.
- Without internet, the Sun block continues and the Weather block becomes "!" when its forecast is too old.
- The change to summer time creates no missing and no double event.
