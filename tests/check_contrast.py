"""Contraste sRGB des palettes intégrées sur un fond de référence sombre."""
import json
from pathlib import Path


def luminance(rgb):
    def linear(channel):
        c = channel / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    if len(rgb) != 7 or not rgb.startswith("#"):
        raise ValueError(rgb)
    r, g, b = map(linear, bytes.fromhex(rgb[1:]))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def check():
    source = Path(__file__).resolve().parents[1] / "managers/theme/theme-manager.src"
    # Le bloc des palettes reste compatible JSON.
    block = source.read_text(encoding="utf-8").split("ThemeManager.presets = ", 1)[1]
    palettes, _ = json.JSONDecoder().raw_decode(block)
    thresholds = {"dark": 4.5, "cyber": 4.5, "high-contrast": 7}
    roles = set("highlight text secondary warning info success danger error".split())
    background = luminance("#121212")
    if palettes.keys() != thresholds.keys():
        raise ValueError("Liste de palettes inattendue")
    for name, palette in palettes.items():
        if palette.keys() != roles:
            raise ValueError(name)
        ratios = {}
        for role, rgb in palette.items():
            low, high = sorted([background, luminance(rgb)])
            ratios[role] = (high + 0.05) / (low + 0.05)
            if ratios[role] < thresholds[name]:
                raise ValueError(f"{name}/{role} {ratios[role]:.3f}")
        print(f"{name} minimum {min(ratios.values()):.3f} ({min(ratios, key=ratios.get)})")


if __name__ == "__main__":
    check()
