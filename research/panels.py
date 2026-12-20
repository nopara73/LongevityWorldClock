"""Inspect the readings behind each candidate panel without loading study data."""

import argparse
import json
from pathlib import Path


def load_catalog():
    path = Path(__file__).with_name("panels.json")
    return json.loads(path.read_text(encoding="utf-8"))


def required_readings(catalog, terms):
    """Count a reading once even when several terms share it."""
    readings = set()
    for term in terms:
        derived = catalog["derived"].get(term)
        readings.update(derived["inputs"] if derived else [term])
    unknown = readings.difference(catalog["readings"])
    if unknown:
        raise ValueError(f"Unknown readings: {sorted(unknown)}")
    return sorted(readings)


def main():
    catalog = load_catalog()
    panels = catalog["panels"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", nargs="?", choices=panels, help="Show all inputs for one panel")
    selected = parser.parse_args().panel

    for name in [selected] if selected else panels:
        terms = panels[name]["terms"]
        readings = required_readings(catalog, terms)
        print(f"{name:12} {len(readings):2} readings   {len(terms):2} terms")
        if selected:
            print("\nReadings")
            for key in readings:
                print(f"  {key:18} {catalog['readings'][key]}")
            print("\nFormula terms")
            for term in terms:
                if term in catalog["derived"]:
                    item = catalog["derived"][term]
                    print(f"  {item['name']} ({', '.join(item['inputs'])})")
                else:
                    print(f"  {catalog['readings'][term]}")


if __name__ == "__main__":
    main()
