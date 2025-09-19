import re
import folium
import pytesseract
from PIL import Image

# Configure Tesseract path if needed (uncomment and set path if it's not in PATH)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_patta(image_path: str):
    """
    Extracts key information from a Patta document image and generates a map file.
    
    Args:
        image_path (str): Path to the Patta image file.
    
    Returns:
        tuple: (patta_info dict, map_file name)
    """

    # Step 1: OCR - Extract text from the image
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)

    # Step 2: Regex patterns for required fields
    patterns = {
        "Name": r"Name\s*:\s*([A-Za-z\s]+)",
        "State": r"State\s*:\s*([A-Za-z\s]+)",
        "District": r"District\s*:\s*([A-Za-z\s]+)",
        "Village": r"Village\s*:\s*([A-Za-z\s]+)",
        "Coordinates": r"Coordinates\s*:\s*([\d\.\-]+,\s*[\d\.\-]+)",
    }

    # Step 3: Extract data
    patta_info = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            patta_info[key] = match.group(1).strip()

    # Step 4: If coordinates found → create map
    map_file = None
    if "Coordinates" in patta_info:
        coords = patta_info["Coordinates"].split(",")
        lat, lon = float(coords[0]), float(coords[1])

        m = folium.Map(location=[lat, lon], zoom_start=15)
        folium.Marker([lat, lon], popup="Patta Location").add_to(m)

        map_file = "patta_map.html"
        m.save(map_file)

    return patta_info, map_file
