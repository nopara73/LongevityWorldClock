"""Validate evidence for the exact measurement available to an ordinary person."""

from urllib.parse import urlsplit


def check_routes(routes, used):
    if set(routes) != set(used):
        raise ValueError("Every reviewed route must have a decision and vice versa.")
    for name, row in routes.items():
        if (
            set(row) - {"route", "allow", "definition", "borderline", "unverified", "reference"}
            or not name.strip()
            or row.get("route") != name
            or type(row.get("allow")) is not bool
            or not row.get("definition", "").strip()
        ):
            raise ValueError(f"Incomplete or obsolete measurement route {name}")
        if "borderline" in row and not (
            row["allow"]
            and isinstance(row["borderline"], str)
            and row["borderline"].strip()
            and row.get("reference")
        ):
            raise ValueError(f"A borderline pass needs a documented route and limitation: {name}")
        if "unverified" in row and (row["unverified"] is not True or row["allow"]):
            raise ValueError(f"Unverified access is insufficient for a pass: {name}")
        if "reference" in row:
            url = urlsplit(row["reference"])
            if url.scheme != "https" or not url.netloc:
                raise ValueError(f"Missing route reference for {name}")
