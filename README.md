# Wedding Weather

A bright, mobile-friendly weather page for December 17, 2026, 5 PM EST at Cinco Farm, 18850 SW 232 Street, Miami, Florida. Intended address: https://howpomp.github.io/isamar/

In repository Settings → Pages, select **GitHub Actions** as the deployment source. The included workflow publishes the site after updating the weather backup. No application dependencies are required. `index.html` contains the complete page.

The page requests NWS grid forecasts, hourly narrative forecasts, KTMB observations, and venue-specific active alerts. If direct access fails, `weather.json` is a timestamped backup refreshed by GitHub Actions approximately every 15 minutes through the event. Workflow delays are possible. Never interpret missing data as a dry forecast or an all-clear. The updater stops downloading after midnight EST following the wedding.

Five hourly columns cover the ten hourly slots from 2 PM through 11 PM. Completed hours roll off automatically. The ceremony card always refers to 5 PM. Forecast lightning risk is an explicitly documented derived assessment, not live detection.

Venue coordinates were geocoded with the US Census address geocoder. KTMB is approximately eight miles northeast; nearby Homestead General does not provide routine METAR observations.
