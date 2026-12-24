"""Renders diagram/diagram.html to diagram.jpg. Needs: pip install playwright pillow"""
import io, shutil
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
chrome = shutil.which("google-chrome") or shutil.which("chromium")
with sync_playwright() as p:
    b = p.chromium.launch(**({"executable_path": chrome} if chrome else {}), args=["--no-sandbox"])
    g = b.new_page(viewport={"width": 2040, "height": 1000}, device_scale_factor=2)
    g.goto((ROOT / "diagram/diagram.html").as_uri()); g.wait_for_timeout(300)
    im = Image.open(io.BytesIO(g.screenshot(full_page=True))).convert("RGB")
im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
im.save(ROOT / "diagram.jpg", quality=88, progressive=True, optimize=True)
print(im.size)
