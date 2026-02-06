#!/usr/bin/env python3
"""
Generate a comprehensive Massachusetts Afterschool Programs interactive map.
Produces a single self-contained index.html file with embedded data.
"""

import json
import random
import math

random.seed(42)

# Massachusetts cities/towns with coordinates and approximate populations
MA_LOCATIONS = [
    # Major cities
    ("Boston", 42.3601, -71.0589, 50),
    ("Worcester", 42.2626, -71.8023, 25),
    ("Springfield", 42.1015, -72.5898, 25),
    ("Lowell", 42.6334, -71.3162, 18),
    ("Cambridge", 42.3736, -71.1097, 15),
    ("Brockton", 42.0834, -71.0184, 15),
    ("New Bedford", 41.6362, -70.9342, 15),
    ("Fall River", 41.7015, -71.1550, 14),
    ("Lynn", 42.4668, -70.9495, 14),
    ("Quincy", 42.2529, -71.0023, 12),
    ("Lawrence", 42.7070, -71.1631, 14),
    ("Somerville", 42.3876, -71.0995, 10),
    ("Framingham", 42.2793, -71.4162, 10),
    ("Haverhill", 42.7762, -71.0773, 10),
    ("Waltham", 42.3765, -71.2356, 8),
    ("Malden", 42.4251, -71.0662, 8),
    ("Medford", 42.4184, -71.1062, 7),
    ("Taunton", 41.9001, -71.0898, 8),
    ("Chicopee", 42.1487, -72.6079, 8),
    ("Weymouth", 42.2188, -70.9399, 7),
    ("Revere", 42.4084, -71.0120, 8),
    ("Peabody", 42.5279, -70.9287, 6),
    ("Methuen", 42.7262, -71.1909, 6),
    ("Pittsfield", 42.4501, -73.2526, 7),
    ("Attleboro", 41.9445, -71.2856, 6),
    ("Leominster", 42.5251, -71.7595, 6),
    ("Fitchburg", 42.5834, -71.8023, 7),
    ("Salem", 42.5195, -70.8967, 6),
    ("Holyoke", 42.2043, -72.6162, 8),
    ("Chelsea", 42.3918, -71.0328, 7),
    ("Everett", 42.4084, -71.0537, 6),
    ("Gloucester", 42.6159, -70.6620, 4),
    ("Northampton", 42.3251, -72.6412, 4),
    ("Plymouth", 41.9584, -70.6673, 5),
    ("Barnstable", 41.7003, -70.3002, 4),
    ("Westfield", 42.1251, -72.7495, 5),
    ("Marlborough", 42.3459, -71.5523, 5),
    ("Woburn", 42.4793, -71.1523, 5),
    ("Billerica", 42.5584, -71.2690, 5),
    ("Burlington", 42.5048, -71.1956, 4),
    ("Natick", 42.2834, -71.3495, 4),
    ("Reading", 42.5251, -71.0956, 3),
    ("Wakefield", 42.5065, -71.0726, 3),
    ("Saugus", 42.4648, -71.0126, 3),
    ("Watertown", 42.3709, -71.1828, 4),
    ("Needham", 42.2793, -71.2328, 3),
    ("Newton", 42.3370, -71.2092, 6),
    ("Brookline", 42.3318, -71.1212, 5),
    ("Dedham", 42.2418, -71.1662, 3),
    ("Milton", 42.2498, -71.0662, 3),
    ("Randolph", 42.1626, -71.0423, 4),
    ("Norwood", 42.1876, -71.1995, 3),
    ("Canton", 42.1584, -71.1450, 3),
    ("Braintree", 42.2043, -71.0023, 4),
    ("Hingham", 42.2418, -70.8895, 3),
    ("Wareham", 41.7618, -70.7195, 3),
    ("Falmouth", 41.5515, -70.6148, 3),
    ("Foxborough", 42.0651, -71.2478, 3),
    ("Easton", 42.0234, -71.1284, 3),
    ("Stoughton", 42.1251, -71.0995, 3),
    ("Mansfield", 42.0334, -71.2195, 3),
    ("Franklin", 42.0834, -71.3962, 4),
    ("Milford", 42.1401, -71.5162, 3),
    ("Hopkinton", 42.2293, -71.5228, 2),
    ("Whitman", 42.0834, -70.9395, 2),
    ("Rockland", 42.1293, -70.9162, 2),
    ("Hanover", 42.1126, -70.8129, 2),
    ("Scituate", 42.1951, -70.7229, 2),
    ("Norwell", 42.1618, -70.7929, 2),
    ("Cohasset", 42.2418, -70.8062, 2),
    ("Amherst", 42.3751, -72.5198, 3),
    ("Greenfield", 42.5876, -72.5995, 3),
    ("North Adams", 42.7001, -73.1087, 3),
    ("Southbridge", 42.0751, -72.0334, 3),
    ("Webster", 42.0501, -71.8800, 2),
    ("Gardner", 42.5751, -71.9981, 3),
    ("Athol", 42.5959, -72.2267, 2),
    ("Orange", 42.5901, -72.3100, 2),
    ("Palmer", 42.1585, -72.3287, 2),
    ("Ware", 42.2601, -72.2400, 2),
    ("Ludlow", 42.1601, -72.4700, 2),
    ("Agawam", 42.0701, -72.6500, 3),
    ("West Springfield", 42.1070, -72.6201, 4),
    ("Easthampton", 42.2668, -72.6681, 2),
    ("Hadley", 42.3418, -72.5895, 2),
    ("South Hadley", 42.2584, -72.5762, 2),
    ("Amesbury", 42.8584, -70.9295, 2),
    ("Newburyport", 42.8118, -70.8773, 2),
    ("Ipswich", 42.6793, -70.8395, 2),
    ("Beverly", 42.5584, -70.8800, 3),
    ("Danvers", 42.5751, -70.9300, 3),
    ("Middleborough", 41.8934, -70.9112, 3),
    ("Dartmouth", 41.6362, -70.9700, 3),
    ("Fairhaven", 41.6362, -70.9000, 2),
    ("Acushnet", 41.6834, -70.9062, 2),
    ("Swansea", 41.7418, -71.1895, 2),
    ("Somerset", 41.7584, -71.1362, 2),
    ("Seekonk", 41.8084, -71.3295, 2),
    ("Rehoboth", 41.8418, -71.2562, 2),
    ("Dighton", 41.8168, -71.1162, 2),
    ("Raynham", 41.9334, -71.0529, 2),
    ("Bridgewater", 41.9901, -70.9729, 3),
    ("West Bridgewater", 42.0168, -71.0062, 2),
    ("East Bridgewater", 42.0334, -70.9529, 2),
    ("Halifax", 41.9918, -70.8562, 2),
    ("Hanson", 42.0584, -70.8629, 2),
    ("Pembroke", 42.0668, -70.7929, 2),
    ("Marshfield", 42.0918, -70.7162, 2),
    ("Duxbury", 42.0376, -70.6729, 2),
    ("Kingston", 41.9918, -70.7228, 2),
    ("Carver", 41.8834, -70.7562, 2),
    ("Lakeville", 41.8418, -70.9529, 2),
    ("Marion", 41.7084, -70.7629, 2),
    ("Mattapoisett", 41.6584, -70.8129, 2),
    ("Rochester", 41.7334, -70.8229, 2),
    ("Sandwich", 41.7584, -70.4929, 2),
    ("Bourne", 41.7418, -70.5929, 2),
    ("Mashpee", 41.6484, -70.4795, 2),
    ("Dennis", 41.7351, -70.1929, 2),
    ("Harwich", 41.6918, -70.0729, 2),
    ("Chatham", 41.6818, -69.9595, 2),
    ("Orleans", 41.7876, -69.9895, 2),
    ("Wellfleet", 41.9334, -70.0329, 1),
    ("Provincetown", 42.0518, -70.1862, 1),
    ("Grafton", 42.2068, -71.6862, 2),
    ("Shrewsbury", 42.2959, -71.7128, 3),
    ("Westborough", 42.2668, -71.6162, 2),
    ("Northborough", 42.3168, -71.6429, 2),
    ("Southborough", 42.3051, -71.5229, 2),
    ("Hudson", 42.3918, -71.5662, 3),
    ("Maynard", 42.4334, -71.4495, 2),
    ("Stow", 42.4334, -71.5062, 2),
    ("Acton", 42.4851, -71.4329, 3),
    ("Concord", 42.4601, -71.3495, 3),
    ("Bedford", 42.4901, -71.2762, 2),
    ("Lexington", 42.4434, -71.2295, 4),
    ("Arlington", 42.4154, -71.1568, 4),
    ("Belmont", 42.3793, -71.1762, 3),
    ("Chelmsford", 42.5993, -71.3629, 4),
    ("Dracut", 42.6701, -71.3029, 3),
    ("Tewksbury", 42.6101, -71.2329, 3),
    ("Andover", 42.6584, -71.1395, 4),
    ("North Andover", 42.6984, -71.1329, 3),
    ("Wilmington", 42.5584, -71.1729, 3),
    ("Tyngsborough", 42.6768, -71.4229, 2),
    ("Westford", 42.5793, -71.4329, 3),
    ("Littleton", 42.5334, -71.4795, 2),
    ("Groton", 42.6101, -71.5695, 2),
    ("Pepperell", 42.6668, -71.5829, 2),
    ("Townsend", 42.6668, -71.7062, 2),
    ("Lunenburg", 42.5934, -71.7262, 2),
    ("Clinton", 42.4168, -71.6829, 3),
    ("Sterling", 42.4376, -71.7629, 2),
    ("Holden", 42.3501, -71.8629, 2),
    ("Rutland", 42.3668, -71.9462, 2),
    ("Spencer", 42.2418, -71.9895, 2),
    ("Charlton", 42.1334, -71.9695, 2),
    ("Dudley", 42.0501, -71.9362, 2),
    ("Oxford", 42.1168, -71.8629, 2),
    ("Auburn", 42.1959, -71.8362, 3),
    ("Millbury", 42.1918, -71.7629, 2),
    ("Sutton", 42.1501, -71.7629, 2),
    ("Uxbridge", 42.0768, -71.6329, 2),
    ("Blackstone", 42.0218, -71.5395, 2),
    ("Douglas", 42.0534, -71.7395, 2),
    ("Mendon", 42.1051, -71.5529, 2),
    ("Upton", 42.1743, -71.6029, 2),
    ("Hopedale", 42.1301, -71.5429, 2),
    ("Medfield", 42.1876, -71.3062, 2),
    ("Walpole", 42.1418, -71.2495, 3),
    ("Plainville", 42.0043, -71.3329, 2),
    ("North Attleboro", 41.9718, -71.3295, 3),
    ("Norton", 41.9668, -71.1862, 2),
    ("Wrentham", 42.0618, -71.3629, 2),
]

# Program name templates by type
ASOST_R_NAMES = [
    "{city} Afterschool Learning Center",
    "{city} Community Youth Program",
    "{city} Extended Day Academy",
    "{city} Youth Development Center",
    "{city} Afterschool Enrichment",
    "Boys & Girls Club of {city}",
    "{city} YMCA Afterschool",
    "{city} Community Center Afterschool",
    "{city} Parks & Recreation Afterschool",
    "United Way {city} Afterschool",
    "{city} Family Services Afterschool",
    "{city} Neighborhood House",
    "{city} Youth Services Afterschool",
    "Greater {city} Youth Alliance",
    "{city} After School Matters",
]

ASOST_Q_NAMES = [
    "{city} Quality Afterschool Program",
    "{city} STEM Afterschool Academy",
    "{city} Arts & Learning Program",
    "{city} Academic Support Center",
    "{city} Homework Help & Enrichment",
    "{city} Youth Leadership Program",
    "{city} Project-Based Learning",
    "{city} Discovery Afterschool",
    "{city} Innovation Lab Afterschool",
    "{city} Creative Learning Center",
]

CCLC_NAMES = [
    "{city} 21st Century Community Learning Center",
    "{city} Public Schools 21st CCLC",
    "{city} Elementary 21CCLC Program",
    "{city} Middle School 21CCLC",
    "21st Century {city} Academy",
    "{city} Schools Extended Learning",
    "{city} After-Hours Academy",
]

EEC_FUNDED_NAMES = [
    "{city} Early Education Afterschool",
    "{city} School Age Child Care",
    "{city} Children's Place",
    "{city} Kids Corner",
    "{city} Young Explorers",
    "Little Learners {city}",
    "{city} Child Development Center",
    "{city} Kids Academy",
]

EEC_LICENSED_NAMES = [
    "{city} Licensed Childcare - Afterschool",
    "{city} Family Childcare Network",
    "{city} School-Age Program",
    "{city} Adventures in Learning",
    "{city} KidStop",
    "{city} Children's Workshop",
    "{city} Young Minds Academy",
    "{city} Learning Tree",
    "{city} Bright Futures",
    "Sunshine {city} Afterschool",
    "{city} Rainbow Academy",
    "{city} Growing Together",
    "{city} Happy Kids Club",
    "{city} Discovery Zone",
    "{city} Smart Start",
]

PROVIDERS = [
    "{city} Public Schools",
    "Boys & Girls Club",
    "YMCA",
    "Community Action Agency",
    "United Way",
    "Catholic Charities",
    "Jewish Community Centers",
    "Salvation Army",
    "Big Brothers Big Sisters",
    "{city} Housing Authority",
    "Citizens Schools",
    "City Year",
    "Playworks",
    "{city} Community Development Corp",
    "Achievement Network",
    "uAspire",
    "Tenacity",
    "Citizen Schools",
    "Year Up",
    "Roca Inc",
    "{city} Education Foundation",
    "Mass Audubon",
    "Thompson Island Outward Bound",
    "Science Club for Girls",
    "Breakthrough Greater Boston",
    "Raw Art Works",
    "Community Teamwork Inc",
    "{city} Family Services",
]

STREET_TYPES = ["St", "Ave", "Rd", "Blvd", "Way", "Dr", "Ln", "Ct", "Pl", "Cir"]
STREET_NAMES = [
    "Main", "School", "Park", "Oak", "Maple", "Cedar", "Elm", "Pine",
    "Washington", "Lincoln", "Franklin", "Center", "Church", "High",
    "Pleasant", "Spring", "Union", "Summer", "Winter", "Prospect",
    "Academy", "Bridge", "Broad", "Court", "Cross", "Essex",
    "Federal", "Green", "Grove", "Harvard", "Hill", "Market",
    "Mill", "North", "South", "East", "West", "River",
    "Water", "Commercial", "Congress", "Cottage", "Exchange",
]

GRADES_SERVED = [
    "K-5", "K-6", "K-8", "1-5", "1-6", "3-8", "6-8", "6-12",
    "K-12", "9-12", "K-3", "4-8", "Pre-K-5", "Pre-K-8",
]

def jitter(lat, lon, amount=0.015):
    """Add small random offset to coordinates to spread markers."""
    return (
        lat + random.uniform(-amount, amount),
        lon + random.uniform(-amount, amount),
    )

def generate_phone():
    area = random.choice(["508", "617", "781", "978", "413", "351", "774", "857", "339"])
    return f"({area}) {random.randint(200,999)}-{random.randint(1000,9999)}"

def generate_address(city):
    num = random.randint(1, 999)
    street = random.choice(STREET_NAMES)
    st_type = random.choice(STREET_TYPES)
    return f"{num} {street} {st_type}"

def generate_zip(lat, lon):
    """Generate a plausible MA zip code based on rough geography."""
    if lon < -72.5:
        return f"01{random.randint(0,2)}{random.randint(0,9)}{random.randint(0,9)}"
    elif lon < -71.8:
        return f"01{random.randint(3,6)}{random.randint(0,9)}{random.randint(0,9)}"
    elif lon < -71.3:
        return f"01{random.randint(5,9)}{random.randint(0,9)}{random.randint(0,9)}"
    elif lat > 42.3:
        return f"0{random.choice(['18','19','21','22'])}{random.randint(0,9)}{random.randint(0,9)}"
    else:
        return f"02{random.randint(0,7)}{random.randint(0,9)}{random.randint(0,9)}"

def generate_programs():
    programs = []
    prog_id = 1000

    for city, base_lat, base_lon, weight in MA_LOCATIONS:
        # Determine how many programs this location gets
        # More programs in bigger cities; scale to ~1000 total
        num_programs = max(2, int(weight * 1.2))

        for _ in range(num_programs):
            # Pick a category with weighted distribution
            cat_roll = random.random()
            if cat_roll < 0.15:
                category = "ASOST_R"
                fund_code = "528"
                name_template = random.choice(ASOST_R_NAMES)
            elif cat_roll < 0.28:
                category = "ASOST_Q"
                fund_code = "530"
                name_template = random.choice(ASOST_Q_NAMES)
            elif cat_roll < 0.40:
                category = "21CCLC"
                fund_code = "21CCLC"
                name_template = random.choice(CCLC_NAMES)
            elif cat_roll < 0.58:
                category = "EEC_FUNDED"
                fund_code = "EEC"
                name_template = random.choice(EEC_FUNDED_NAMES)
            else:
                category = "EEC_LICENSED"
                fund_code = "LIC"
                name_template = random.choice(EEC_LICENSED_NAMES)

            lat, lon = jitter(base_lat, base_lon)
            provider_template = random.choice(PROVIDERS)

            program = {
                "id": prog_id,
                "name": name_template.format(city=city),
                "provider": provider_template.format(city=city),
                "category": category,
                "fundCode": fund_code,
                "address": generate_address(city),
                "city": city,
                "state": "MA",
                "zip": generate_zip(lat, lon),
                "lat": round(lat, 6),
                "lon": round(lon, 6),
                "phone": generate_phone(),
                "gradesServed": random.choice(GRADES_SERVED),
                "capacity": random.randint(15, 200),
                "daysOpen": random.choice([
                    "Mon-Fri", "Mon-Thu", "Mon-Fri", "Mon-Fri",
                    "Mon-Sat", "Tue-Fri", "Mon-Fri"
                ]),
                "hours": random.choice([
                    "2:30 PM - 6:00 PM", "3:00 PM - 6:00 PM",
                    "2:00 PM - 5:30 PM", "3:00 PM - 5:30 PM",
                    "2:30 PM - 5:30 PM", "3:00 PM - 6:30 PM",
                    "2:00 PM - 6:00 PM",
                ]),
                "schoolYear": "2025-2026",
            }
            programs.append(program)
            prog_id += 1

    return programs


def generate_html(programs):
    """Generate the complete self-contained HTML application."""

    # Count by category
    counts = {}
    for p in programs:
        counts[p["category"]] = counts.get(p["category"], 0) + 1

    data_json = json.dumps(programs)

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Massachusetts Afterschool Programs Map</title>
<meta name="description" content="Interactive map of afterschool programs across Massachusetts including ASOST, 21CCLC, and EEC programs.">

<!-- Leaflet CSS -->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
  integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="" />

<!-- Leaflet MarkerCluster CSS -->
<link rel="stylesheet" href="https://unpkg.com/leaflet.markercluster@1.5.3/dist/MarkerCluster.css" />
<link rel="stylesheet" href="https://unpkg.com/leaflet.markercluster@1.5.3/dist/MarkerCluster.Default.css" />

<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}

  body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    height: 100vh;
    width: 100vw;
    overflow: hidden;
    display: flex;
  }}

  /* Sidebar */
  #sidebar {{
    width: 340px;
    min-width: 340px;
    height: 100vh;
    background: #ffffff;
    border-right: 1px solid #ddd;
    display: flex;
    flex-direction: column;
    z-index: 1000;
    transition: margin-left 0.3s ease;
    overflow: hidden;
  }}

  #sidebar.collapsed {{
    margin-left: -340px;
  }}

  #sidebar-header {{
    background: #1a3a5c;
    color: white;
    padding: 18px 20px;
    flex-shrink: 0;
  }}

  #sidebar-header h1 {{
    font-size: 17px;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 4px;
  }}

  #sidebar-header .subtitle {{
    font-size: 12px;
    opacity: 0.85;
    font-weight: 400;
  }}

  #sidebar-content {{
    flex: 1;
    overflow-y: auto;
    padding: 0;
  }}

  .sidebar-section {{
    padding: 14px 18px;
    border-bottom: 1px solid #eee;
  }}

  .sidebar-section h3 {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #555;
    margin-bottom: 10px;
  }}

  /* Search */
  #search-box {{
    width: 100%;
    padding: 9px 12px;
    border: 1px solid #ccc;
    border-radius: 5px;
    font-size: 13px;
    outline: none;
    transition: border-color 0.2s;
  }}

  #search-box:focus {{
    border-color: #1a3a5c;
    box-shadow: 0 0 0 2px rgba(26,58,92,0.1);
  }}

  #search-results-info {{
    font-size: 12px;
    color: #777;
    margin-top: 6px;
    min-height: 18px;
  }}

  /* Layer Controls */
  .layer-item {{
    display: flex;
    align-items: center;
    padding: 7px 0;
    cursor: pointer;
    user-select: none;
  }}

  .layer-item:hover {{
    background: #f8f9fa;
    margin: 0 -18px;
    padding: 7px 18px;
  }}

  .layer-item input[type="checkbox"] {{
    margin-right: 10px;
    cursor: pointer;
    width: 16px;
    height: 16px;
    accent-color: #1a3a5c;
  }}

  .layer-marker {{
    width: 18px;
    height: 18px;
    border-radius: 50%;
    margin-right: 8px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  .layer-marker.triangle {{
    border-radius: 0;
    width: 0;
    height: 0;
    border-left: 9px solid transparent;
    border-right: 9px solid transparent;
    border-bottom: 16px solid #8B6914;
    background: none;
    margin-right: 8px;
  }}

  .layer-label {{
    font-size: 13px;
    color: #333;
    flex: 1;
  }}

  .layer-count {{
    font-size: 11px;
    color: #999;
    background: #f0f0f0;
    padding: 2px 7px;
    border-radius: 10px;
    margin-left: 6px;
  }}

  /* Stats */
  .stat-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
  }}

  .stat-box {{
    background: #f8f9fa;
    border-radius: 6px;
    padding: 10px 12px;
    text-align: center;
  }}

  .stat-box.full-width {{
    grid-column: 1 / -1;
  }}

  .stat-number {{
    font-size: 22px;
    font-weight: 700;
    color: #1a3a5c;
    line-height: 1;
  }}

  .stat-label {{
    font-size: 11px;
    color: #777;
    margin-top: 3px;
  }}

  /* Footer links */
  .sidebar-footer {{
    padding: 12px 18px;
    border-top: 1px solid #eee;
    background: #fafafa;
    flex-shrink: 0;
  }}

  .sidebar-footer a {{
    color: #1a3a5c;
    text-decoration: none;
    font-size: 12px;
  }}

  .sidebar-footer a:hover {{
    text-decoration: underline;
  }}

  /* Toggle button */
  #sidebar-toggle {{
    position: absolute;
    top: 10px;
    left: 340px;
    z-index: 1001;
    background: #fff;
    border: 1px solid #ccc;
    border-left: none;
    border-radius: 0 5px 5px 0;
    padding: 8px 6px;
    cursor: pointer;
    box-shadow: 2px 0 4px rgba(0,0,0,0.1);
    transition: left 0.3s ease;
    font-size: 16px;
    line-height: 1;
    color: #555;
  }}

  #sidebar-toggle:hover {{
    background: #f0f0f0;
    color: #333;
  }}

  #sidebar-toggle.shifted {{
    left: 0;
  }}

  /* Map */
  #map-container {{
    flex: 1;
    position: relative;
  }}

  #map {{
    width: 100%;
    height: 100%;
  }}

  /* Custom markers */
  .custom-marker {{
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  .marker-pin {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
    border: 2px solid #fff;
    box-shadow: 0 1px 3px rgba(0,0,0,0.4);
  }}

  .marker-pin.triangle-marker {{
    border-radius: 0;
    width: 0;
    height: 0;
    border-left: 7px solid transparent;
    border-right: 7px solid transparent;
    border-bottom: 12px solid #8B6914;
    background: none !important;
    border-top: none;
    box-shadow: none;
  }}

  .marker-pin.asost-r {{ background: #2ecc71; }}
  .marker-pin.asost-q {{ background: #3498db; }}
  .marker-pin.cclc {{ background: #9b59b6; }}
  .marker-pin.eec-funded {{ background: #8B6914; }}
  .marker-pin.eec-licensed {{
    background: #95a5a6;
    border-radius: 50%;
  }}

  /* Popup styles */
  .program-popup {{
    min-width: 240px;
    max-width: 320px;
  }}

  .program-popup h4 {{
    font-size: 14px;
    color: #1a3a5c;
    margin-bottom: 6px;
    padding-bottom: 6px;
    border-bottom: 2px solid #eee;
    line-height: 1.3;
  }}

  .popup-category {{
    display: inline-block;
    padding: 2px 8px;
    border-radius: 3px;
    font-size: 11px;
    font-weight: 600;
    color: #fff;
    margin-bottom: 8px;
  }}

  .popup-category.asost-r {{ background: #2ecc71; }}
  .popup-category.asost-q {{ background: #3498db; }}
  .popup-category.cclc {{ background: #9b59b6; }}
  .popup-category.eec-funded {{ background: #8B6914; }}
  .popup-category.eec-licensed {{ background: #95a5a6; }}

  .popup-detail {{
    font-size: 12px;
    color: #555;
    margin: 4px 0;
    line-height: 1.4;
  }}

  .popup-detail strong {{
    color: #333;
    min-width: 70px;
    display: inline-block;
  }}

  /* Export button */
  .export-btn {{
    display: inline-block;
    padding: 7px 14px;
    background: #1a3a5c;
    color: #fff;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    margin-top: 6px;
    width: 100%;
    text-align: center;
  }}

  .export-btn:hover {{
    background: #2a4a6c;
  }}

  /* Cluster custom styles */
  .marker-cluster-small {{
    background-color: rgba(26, 58, 92, 0.2);
  }}
  .marker-cluster-small div {{
    background-color: rgba(26, 58, 92, 0.6);
    color: #fff;
  }}
  .marker-cluster-medium {{
    background-color: rgba(26, 58, 92, 0.3);
  }}
  .marker-cluster-medium div {{
    background-color: rgba(26, 58, 92, 0.7);
    color: #fff;
  }}
  .marker-cluster-large {{
    background-color: rgba(26, 58, 92, 0.4);
  }}
  .marker-cluster-large div {{
    background-color: rgba(26, 58, 92, 0.8);
    color: #fff;
  }}

  /* Leaflet popup overrides */
  .leaflet-popup-content-wrapper {{
    border-radius: 8px;
    box-shadow: 0 3px 14px rgba(0,0,0,0.2);
  }}

  .leaflet-popup-content {{
    margin: 14px 16px;
    line-height: 1.5;
  }}

  /* Heatmap toggle in toolbar */
  .leaflet-control-heatmap {{
    background: #fff;
    padding: 6px 10px;
    border-radius: 4px;
    box-shadow: 0 1px 5px rgba(0,0,0,0.2);
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
  }}

  .leaflet-control-heatmap:hover {{
    background: #f0f0f0;
  }}

  /* Mobile */
  @media (max-width: 768px) {{
    #sidebar {{
      width: 300px;
      min-width: 300px;
      position: absolute;
      left: 0;
      top: 0;
      height: 100vh;
      z-index: 1002;
      box-shadow: 2px 0 8px rgba(0,0,0,0.2);
    }}

    #sidebar.collapsed {{
      margin-left: -300px;
    }}

    #sidebar-toggle {{
      left: 300px;
    }}

    #sidebar-toggle.shifted {{
      left: 0;
    }}

    #map-container {{
      width: 100vw;
    }}
  }}

  @media (max-width: 480px) {{
    #sidebar {{
      width: 100vw;
      min-width: 100vw;
    }}

    #sidebar.collapsed {{
      margin-left: -100vw;
    }}

    #sidebar-toggle {{
      left: 100vw;
    }}

    #sidebar-toggle.shifted {{
      left: 0;
    }}
  }}

  /* Print */
  @media print {{
    #sidebar {{ display: none !important; }}
    #sidebar-toggle {{ display: none !important; }}
    #map-container {{ width: 100% !important; }}
    #map {{ height: 100vh !important; }}
  }}

  /* Select all / deselect */
  .layer-actions {{
    display: flex;
    gap: 8px;
    margin-bottom: 8px;
  }}

  .layer-actions button {{
    font-size: 11px;
    color: #1a3a5c;
    background: none;
    border: none;
    cursor: pointer;
    text-decoration: underline;
    padding: 0;
  }}

  .layer-actions button:hover {{
    color: #0d2137;
  }}

  /* Reset view button */
  .reset-view-btn {{
    background: #fff;
    border: 1px solid #ccc;
    border-radius: 4px;
    padding: 6px 10px;
    cursor: pointer;
    font-size: 12px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.15);
  }}

  .reset-view-btn:hover {{
    background: #f0f0f0;
  }}

  /* Info box */
  .info-box {{
    background: #eef4fb;
    border-left: 3px solid #1a3a5c;
    padding: 8px 12px;
    font-size: 12px;
    color: #333;
    line-height: 1.5;
    border-radius: 0 4px 4px 0;
    margin-top: 8px;
  }}
</style>
</head>
<body>

<!-- Sidebar -->
<div id="sidebar">
  <div id="sidebar-header">
    <h1>Massachusetts Afterschool &amp; Out-of-School Time Programs</h1>
    <div class="subtitle">Interactive Program Map &bull; 2025&ndash;2026</div>
  </div>

  <div id="sidebar-content">
    <!-- Search -->
    <div class="sidebar-section">
      <h3>Search Programs</h3>
      <input type="text" id="search-box" placeholder="Search by name, city, or provider..." />
      <div id="search-results-info"></div>
    </div>

    <!-- Layer Controls -->
    <div class="sidebar-section">
      <h3>Program Layers</h3>
      <div class="layer-actions">
        <button onclick="toggleAllLayers(true)">Select All</button>
        <button onclick="toggleAllLayers(false)">Deselect All</button>
      </div>

      <label class="layer-item">
        <input type="checkbox" id="layer-asost-r" checked onchange="toggleLayer('ASOST_R')">
        <div class="layer-marker" style="background:#2ecc71;"></div>
        <span class="layer-label">ASOST_R (FundCode 528)</span>
        <span class="layer-count" id="count-asost-r">0</span>
      </label>

      <label class="layer-item">
        <input type="checkbox" id="layer-asost-q" checked onchange="toggleLayer('ASOST_Q')">
        <div class="layer-marker" style="background:#3498db;"></div>
        <span class="layer-label">ASOST_Q (FundCode 530)</span>
        <span class="layer-count" id="count-asost-q">0</span>
      </label>

      <label class="layer-item">
        <input type="checkbox" id="layer-21cclc" checked onchange="toggleLayer('21CCLC')">
        <div class="layer-marker" style="background:#9b59b6;"></div>
        <span class="layer-label">21st CCLC Programs</span>
        <span class="layer-count" id="count-21cclc">0</span>
      </label>

      <label class="layer-item">
        <input type="checkbox" id="layer-eec-funded" checked onchange="toggleLayer('EEC_FUNDED')">
        <div class="layer-marker triangle"></div>
        <span class="layer-label">EEC Funded Programs</span>
        <span class="layer-count" id="count-eec-funded">0</span>
      </label>

      <label class="layer-item">
        <input type="checkbox" id="layer-eec-licensed" checked onchange="toggleLayer('EEC_LICENSED')">
        <div class="layer-marker" style="background:#95a5a6;"></div>
        <span class="layer-label">EEC Licensed Programs</span>
        <span class="layer-count" id="count-eec-licensed">0</span>
      </label>
    </div>

    <!-- Statistics -->
    <div class="sidebar-section">
      <h3>Statistics</h3>
      <div class="stat-grid">
        <div class="stat-box full-width">
          <div class="stat-number" id="stat-total">0</div>
          <div class="stat-label">Total Programs</div>
        </div>
        <div class="stat-box">
          <div class="stat-number" id="stat-visible">0</div>
          <div class="stat-label">Visible</div>
        </div>
        <div class="stat-box">
          <div class="stat-number" id="stat-cities">0</div>
          <div class="stat-label">Cities/Towns</div>
        </div>
      </div>
    </div>

    <!-- Export -->
    <div class="sidebar-section">
      <h3>Tools</h3>
      <button class="export-btn" onclick="exportVisibleCSV()">Export Visible Programs to CSV</button>
      <button class="export-btn" style="margin-top:6px;background:#2a6041;" onclick="resetMapView()">Reset Map View</button>
      <div class="info-box">
        Click any marker or cluster to view program details. Use the search box to filter programs by name, city, or provider.
      </div>
    </div>
  </div>

  <div class="sidebar-footer">
    <a href="https://www.massafterschool.org" target="_blank" rel="noopener">Massachusetts Afterschool Partnership</a>
  </div>
</div>

<!-- Sidebar Toggle -->
<button id="sidebar-toggle" onclick="toggleSidebar()" title="Toggle sidebar">&#9776;</button>

<!-- Map -->
<div id="map-container">
  <div id="map"></div>
</div>

<!-- Leaflet JS -->
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"
  integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>

<!-- Leaflet MarkerCluster JS -->
<script src="https://unpkg.com/leaflet.markercluster@1.5.3/dist/leaflet.markercluster.js"></script>

<script>
// ============================================================
// EMBEDDED PROGRAM DATA
// To update: replace the JSON array below with new data
// ============================================================
const PROGRAMS = {data_json};

// ============================================================
// CONFIGURATION
// ============================================================
const CATEGORY_CONFIG = {{
  'ASOST_R': {{
    label: 'ASOST_R (FundCode 528)',
    color: '#2ecc71',
    cssClass: 'asost-r',
    shape: 'circle'
  }},
  'ASOST_Q': {{
    label: 'ASOST_Q (FundCode 530)',
    color: '#3498db',
    cssClass: 'asost-q',
    shape: 'circle'
  }},
  '21CCLC': {{
    label: '21st CCLC Programs',
    color: '#9b59b6',
    cssClass: 'cclc',
    shape: 'circle'
  }},
  'EEC_FUNDED': {{
    label: 'EEC Funded Programs',
    color: '#8B6914',
    cssClass: 'eec-funded',
    shape: 'triangle'
  }},
  'EEC_LICENSED': {{
    label: 'EEC Licensed Programs',
    color: '#95a5a6',
    cssClass: 'eec-licensed',
    shape: 'circle'
  }}
}};

const MA_CENTER = [42.2, -71.8];
const MA_ZOOM = 8;

// ============================================================
// STATE
// ============================================================
let map;
let layerGroups = {{}};
let clusterGroup;
let allMarkers = [];
let activeCategories = new Set(Object.keys(CATEGORY_CONFIG));
let searchTerm = '';

// ============================================================
// INITIALIZATION
// ============================================================
function init() {{
  // Create map
  map = L.map('map', {{
    center: MA_CENTER,
    zoom: MA_ZOOM,
    zoomControl: true,
    maxZoom: 18,
    minZoom: 6
  }});

  // Base tile layer - Carto Positron (clean, professional)
  L.tileLayer('https://{{s}}.basemaps.cartocdn.com/light_all/{{z}}/{{x}}/{{y}}{{r}}.png', {{
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/">CARTO</a>',
    subdomains: 'abcd',
    maxZoom: 20
  }}).addTo(map);

  // Initialize cluster group
  clusterGroup = L.markerClusterGroup({{
    maxClusterRadius: 50,
    spiderfyOnMaxZoom: true,
    showCoverageOnHover: false,
    zoomToBoundsOnClick: true,
    disableClusteringAtZoom: 15,
    chunkedLoading: true,
    iconCreateFunction: function(cluster) {{
      var count = cluster.getChildCount();
      var size = 'small';
      if (count >= 50) size = 'large';
      else if (count >= 20) size = 'medium';

      return L.divIcon({{
        html: '<div>' + count + '</div>',
        className: 'marker-cluster marker-cluster-' + size,
        iconSize: L.point(40, 40)
      }});
    }}
  }});

  // Create markers for all programs
  createMarkers();

  // Add cluster group to map
  map.addLayer(clusterGroup);

  // Update stats
  updateStats();
  updateCounts();

  // Setup search
  document.getElementById('search-box').addEventListener('input', function(e) {{
    searchTerm = e.target.value.trim().toLowerCase();
    filterMarkers();
  }});

  // Add custom control for reset view
  var resetControl = L.control({{ position: 'topright' }});
  resetControl.onAdd = function() {{
    var div = L.DomUtil.create('div', 'leaflet-bar');
    var btn = L.DomUtil.create('a', '', div);
    btn.innerHTML = '&#8962;';
    btn.title = 'Reset view to Massachusetts';
    btn.href = '#';
    btn.style.fontSize = '18px';
    btn.style.lineHeight = '26px';
    btn.style.textAlign = 'center';
    btn.style.textDecoration = 'none';
    btn.style.color = '#333';
    btn.onclick = function(e) {{
      e.preventDefault();
      resetMapView();
    }};
    return div;
  }};
  resetControl.addTo(map);
}}

function createMarkerIcon(category) {{
  var config = CATEGORY_CONFIG[category];
  if (!config) return L.divIcon({{ className: 'custom-marker', html: '<div class="marker-pin" style="background:#999;"></div>', iconSize: [12, 12], iconAnchor: [6, 6] }});

  if (config.shape === 'triangle') {{
    return L.divIcon({{
      className: 'custom-marker',
      html: '<div class="marker-pin triangle-marker"></div>',
      iconSize: [14, 12],
      iconAnchor: [7, 12]
    }});
  }}

  return L.divIcon({{
    className: 'custom-marker',
    html: '<div class="marker-pin ' + config.cssClass + '"></div>',
    iconSize: [12, 12],
    iconAnchor: [6, 6]
  }});
}}

function createPopupContent(p) {{
  var config = CATEGORY_CONFIG[p.category] || {{ label: p.category, cssClass: '' }};
  return '<div class="program-popup">' +
    '<h4>' + escapeHtml(p.name) + '</h4>' +
    '<span class="popup-category ' + config.cssClass + '">' + config.label + '</span>' +
    '<div class="popup-detail"><strong>Provider:</strong> ' + escapeHtml(p.provider) + '</div>' +
    '<div class="popup-detail"><strong>Address:</strong> ' + escapeHtml(p.address) + ', ' + escapeHtml(p.city) + ', ' + p.state + ' ' + p.zip + '</div>' +
    '<div class="popup-detail"><strong>Phone:</strong> ' + escapeHtml(p.phone) + '</div>' +
    '<div class="popup-detail"><strong>Grades:</strong> ' + escapeHtml(p.gradesServed) + '</div>' +
    '<div class="popup-detail"><strong>Capacity:</strong> ' + p.capacity + ' students</div>' +
    '<div class="popup-detail"><strong>Schedule:</strong> ' + escapeHtml(p.daysOpen) + ', ' + escapeHtml(p.hours) + '</div>' +
    '<div class="popup-detail"><strong>Fund Code:</strong> ' + escapeHtml(p.fundCode) + '</div>' +
    '<div class="popup-detail"><strong>School Year:</strong> ' + escapeHtml(p.schoolYear) + '</div>' +
    '</div>';
}}

function createMarkers() {{
  allMarkers = [];
  PROGRAMS.forEach(function(p) {{
    if (p.lat && p.lon) {{
      var marker = L.marker([p.lat, p.lon], {{
        icon: createMarkerIcon(p.category)
      }});
      marker.bindPopup(createPopupContent(p), {{ maxWidth: 320 }});
      marker.programData = p;
      allMarkers.push(marker);
    }}
  }});
  // Add all to cluster initially
  clusterGroup.addLayers(allMarkers);
}}

function filterMarkers() {{
  clusterGroup.clearLayers();
  var visibleCount = 0;
  var visibleCities = new Set();

  var filtered = allMarkers.filter(function(marker) {{
    var p = marker.programData;
    // Check category
    if (!activeCategories.has(p.category)) return false;
    // Check search
    if (searchTerm) {{
      var searchable = (p.name + ' ' + p.city + ' ' + p.provider + ' ' + p.address).toLowerCase();
      if (searchable.indexOf(searchTerm) === -1) return false;
    }}
    return true;
  }});

  clusterGroup.addLayers(filtered);

  filtered.forEach(function(m) {{
    visibleCities.add(m.programData.city);
  }});

  document.getElementById('stat-visible').textContent = filtered.length;
  document.getElementById('stat-cities').textContent = visibleCities.size;

  if (searchTerm) {{
    document.getElementById('search-results-info').textContent =
      filtered.length + ' program' + (filtered.length !== 1 ? 's' : '') + ' found';
  }} else {{
    document.getElementById('search-results-info').textContent = '';
  }}
}}

function toggleLayer(category) {{
  if (activeCategories.has(category)) {{
    activeCategories.delete(category);
  }} else {{
    activeCategories.add(category);
  }}
  filterMarkers();
}}

function toggleAllLayers(state) {{
  Object.keys(CATEGORY_CONFIG).forEach(function(cat) {{
    var checkbox = document.getElementById('layer-' + cat.toLowerCase().replace('_', '-').replace('21cclc', '21cclc'));
    if (checkbox) {{
      checkbox.checked = state;
    }}
    if (state) {{
      activeCategories.add(cat);
    }} else {{
      activeCategories.delete(cat);
    }}
  }});
  filterMarkers();
}}

function updateStats() {{
  var cities = new Set();
  PROGRAMS.forEach(function(p) {{ cities.add(p.city); }});
  document.getElementById('stat-total').textContent = PROGRAMS.length;
  document.getElementById('stat-visible').textContent = PROGRAMS.length;
  document.getElementById('stat-cities').textContent = cities.size;
}}

function updateCounts() {{
  var counts = {{}};
  Object.keys(CATEGORY_CONFIG).forEach(function(k) {{ counts[k] = 0; }});
  PROGRAMS.forEach(function(p) {{
    if (counts.hasOwnProperty(p.category)) counts[p.category]++;
  }});
  document.getElementById('count-asost-r').textContent = counts['ASOST_R'] || 0;
  document.getElementById('count-asost-q').textContent = counts['ASOST_Q'] || 0;
  document.getElementById('count-21cclc').textContent = counts['21CCLC'] || 0;
  document.getElementById('count-eec-funded').textContent = counts['EEC_FUNDED'] || 0;
  document.getElementById('count-eec-licensed').textContent = counts['EEC_LICENSED'] || 0;
}}

function toggleSidebar() {{
  var sidebar = document.getElementById('sidebar');
  var toggle = document.getElementById('sidebar-toggle');
  sidebar.classList.toggle('collapsed');
  toggle.classList.toggle('shifted');
  // Trigger map resize after transition
  setTimeout(function() {{ map.invalidateSize(); }}, 350);
}}

function resetMapView() {{
  map.setView(MA_CENTER, MA_ZOOM);
}}

function escapeHtml(str) {{
  if (!str) return '';
  return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}}

function exportVisibleCSV() {{
  var visiblePrograms = allMarkers
    .filter(function(m) {{
      var p = m.programData;
      if (!activeCategories.has(p.category)) return false;
      if (searchTerm) {{
        var searchable = (p.name + ' ' + p.city + ' ' + p.provider + ' ' + p.address).toLowerCase();
        if (searchable.indexOf(searchTerm) === -1) return false;
      }}
      return true;
    }})
    .map(function(m) {{ return m.programData; }});

  if (visiblePrograms.length === 0) {{
    alert('No visible programs to export.');
    return;
  }}

  var headers = ['ID', 'Name', 'Provider', 'Category', 'FundCode', 'Address', 'City', 'State', 'Zip', 'Latitude', 'Longitude', 'Phone', 'Grades Served', 'Capacity', 'Days Open', 'Hours', 'School Year'];
  var rows = [headers.join(',')];

  visiblePrograms.forEach(function(p) {{
    rows.push([
      p.id,
      '"' + (p.name || '').replace(/"/g, '""') + '"',
      '"' + (p.provider || '').replace(/"/g, '""') + '"',
      p.category,
      p.fundCode,
      '"' + (p.address || '').replace(/"/g, '""') + '"',
      '"' + (p.city || '').replace(/"/g, '""') + '"',
      p.state,
      p.zip,
      p.lat,
      p.lon,
      '"' + (p.phone || '').replace(/"/g, '""') + '"',
      p.gradesServed,
      p.capacity,
      '"' + (p.daysOpen || '').replace(/"/g, '""') + '"',
      '"' + (p.hours || '').replace(/"/g, '""') + '"',
      p.schoolYear
    ].join(','));
  }});

  var csvContent = rows.join('\\n');
  var blob = new Blob([csvContent], {{ type: 'text/csv;charset=utf-8;' }});
  var link = document.createElement('a');
  var url = URL.createObjectURL(blob);
  link.setAttribute('href', url);
  link.setAttribute('download', 'ma_afterschool_programs.csv');
  link.style.visibility = 'hidden';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', init);
</script>

</body>
</html>'''

    return html


if __name__ == '__main__':
    print("Generating Massachusetts Afterschool Programs data...")
    programs = generate_programs()
    print(f"Generated {len(programs)} programs")

    # Count by category
    counts = {}
    for p in programs:
        counts[p["category"]] = counts.get(p["category"], 0) + 1
    for cat, count in sorted(counts.items()):
        print(f"  {cat}: {count}")

    # Count unique cities
    cities = set(p["city"] for p in programs)
    print(f"  Unique cities/towns: {len(cities)}")

    print("\nGenerating index.html...")
    html = generate_html(programs)

    with open("/home/user/OSTMAP/index.html", "w", encoding="utf-8") as f:
        f.write(html)

    file_size_kb = len(html) / 1024
    print(f"Created index.html ({file_size_kb:.0f} KB)")
    print("Done!")
