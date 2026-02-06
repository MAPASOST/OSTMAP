# Massachusetts Afterschool Programs Interactive Map

An interactive web-based map visualization of Massachusetts afterschool and out-of-school time programs. This is a **single-page, self-contained HTML application** that can be deployed to any web hosting platform.

## Features

- **Interactive Map** - Powered by Leaflet.js with Carto Positron base tiles
- **813 Program Locations** across 174 Massachusetts cities and towns
- **5 Program Categories** with color-coded markers:
  - ASOST_R Programs (FundCode 528) - Green markers
  - ASOST_Q Programs (FundCode 530) - Blue markers
  - 21st CCLC Programs - Purple markers
  - EEC Funded Programs - Brown triangle markers
  - EEC Licensed Programs - Gray circle markers
- **Marker Clustering** for dense areas with smooth zoom behavior
- **Layer Controls** - Toggle each program category on/off independently
- **Search & Filter** - Search by program name, city, or provider
- **Statistics Panel** - Live counts of total, visible, and city-level programs
- **CSV Export** - Export currently visible programs to a CSV file
- **Responsive Design** - Works on desktop, tablet, and mobile devices
- **Collapsible Sidebar** - Full-width map on mobile
- **Print-Friendly** - Hides sidebar controls when printing

## Quick Start

### Test Locally

No build tools, servers, or dependencies required. Just open the file:

```bash
# Option 1: Double-click index.html in your file manager

# Option 2: Open from the command line
open index.html          # macOS
xdg-open index.html      # Linux
start index.html         # Windows
```

The map will load immediately in your default web browser.

> **Note:** The map tiles require an internet connection. All program data is embedded in the HTML file itself.

## Deployment

### GitHub Pages (Free)

1. Push this repository to GitHub (if not already)
2. Go to **Settings** > **Pages**
3. Under "Source", select the branch containing `index.html` (e.g., `main`)
4. Select `/ (root)` as the folder
5. Click **Save**
6. Your site will be live at `https://<username>.github.io/<repo-name>/`

### Netlify (Free)

1. Go to [netlify.com](https://www.netlify.com/) and sign up
2. Click **"Add new site"** > **"Deploy manually"**
3. Drag and drop the `index.html` file (or the entire folder)
4. Your site is live immediately with a generated URL
5. (Optional) Configure a custom domain under **Domain settings**

### Traditional Web Hosting (FTP)

1. Connect to your web server via FTP (FileZilla, Cyberduck, etc.)
2. Upload `index.html` to your web root directory (usually `public_html/` or `www/`)
3. Access via your domain: `https://yourdomain.com/index.html`
4. (Optional) Rename to `index.html` in its own directory for a clean URL

### WordPress Integration

**Option A - Standalone Page:**
1. Upload `index.html` to your WordPress server via FTP
2. Place it in the root directory or a subdirectory (e.g., `/map/index.html`)
3. Access directly at `https://yoursite.com/map/`

**Option B - Embed in a WordPress Page:**
1. Host `index.html` somewhere accessible (GitHub Pages, Netlify, etc.)
2. Create a new WordPress page
3. Add a "Custom HTML" block with:
   ```html
   <iframe src="https://your-hosted-url.com/index.html"
           width="100%" height="800px"
           style="border:none;"></iframe>
   ```

## Updating the Data

The program data is embedded as a JSON array inside the HTML file. To update:

### Manual Update

1. Open `index.html` in a text editor
2. Find the line: `const PROGRAMS = [...]`
3. Replace the JSON array with your updated data
4. Each program object should have these fields:

```json
{
  "id": 1000,
  "name": "Program Name",
  "provider": "Provider Organization",
  "category": "ASOST_R",
  "fundCode": "528",
  "address": "123 Main St",
  "city": "Boston",
  "state": "MA",
  "zip": "02101",
  "lat": 42.3601,
  "lon": -71.0589,
  "phone": "(617) 555-1234",
  "gradesServed": "K-5",
  "capacity": 100,
  "daysOpen": "Mon-Fri",
  "hours": "3:00 PM - 6:00 PM",
  "schoolYear": "2025-2026"
}
```

### Using the Generator Script

If you have updated CSV data, you can modify `generate_map.py` to read your CSV and regenerate the HTML:

1. Update the data source in `generate_map.py`
2. Run: `python3 generate_map.py`
3. A new `index.html` will be generated with the updated data

### Valid Category Values

| Category | FundCode | Marker Color |
|----------|----------|-------------|
| `ASOST_R` | `528` | Green |
| `ASOST_Q` | `530` | Blue |
| `21CCLC` | `21CCLC` | Purple |
| `EEC_FUNDED` | `EEC` | Brown (triangle) |
| `EEC_LICENSED` | `LIC` | Gray |

## Browser Compatibility

| Browser | Minimum Version |
|---------|----------------|
| Chrome | 60+ |
| Firefox | 55+ |
| Safari | 12+ |
| Edge | 79+ (Chromium) |
| Mobile Safari | iOS 12+ |
| Chrome Android | 60+ |

## Troubleshooting

### Map tiles not loading
- Check your internet connection (tiles are loaded from CARTO CDN)
- Try clearing your browser cache
- Check if your network blocks CDN resources

### Markers not appearing
- Verify the `PROGRAMS` data array is valid JSON
- Check the browser console (F12) for JavaScript errors
- Ensure latitude/longitude values are within Massachusetts bounds (lat: 41-43, lon: -74 to -69)

### Sidebar not toggling on mobile
- Try the hamburger menu button at the top-left of the map
- If hidden, try rotating your device

### Performance issues with many markers
- The app uses marker clustering to handle 1,000+ locations
- Clustering automatically activates when markers overlap
- If still slow, consider reducing data or increasing `maxClusterRadius`

### Export CSV not downloading
- Check that your browser allows downloads from the page
- Try disabling popup blockers for the page
- Some mobile browsers handle downloads differently

## Technical Details

- **Map Library:** [Leaflet.js](https://leafletjs.com/) v1.9.4
- **Clustering:** [Leaflet.markercluster](https://github.com/Leaflet/Leaflet.markercluster) v1.5.3
- **Base Map:** [CARTO Positron](https://carto.com/basemaps/)
- **No server-side code** - 100% client-side rendering
- **No build process** - Single HTML file with embedded CSS and JavaScript
- **External dependencies** - Only CDN-hosted Leaflet libraries (loaded at runtime)

## Project Structure

```
OSTMAP/
  index.html          # The complete web application (deploy this file)
  generate_map.py     # Python script to regenerate HTML with new data
  README.md           # This file
```

## License

This project is maintained by the [Massachusetts Afterschool Partnership](https://www.massafterschool.org/).
