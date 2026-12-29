"""Download of crashes (CONASET) and road network (Overture Maps)."""

import time

import pandas as pd
import requests

from src import config


def query_conaset(session, url, attempts=6, **params):
    """Query the API and retry, because the server sometimes times out."""
    for attempt in range(1, attempts + 1):
        try:
            response = session.get(f"{url}/query", params={"f": "json", **params}, timeout=90)
            response.raise_for_status()
            data = response.json()
            if "error" in data:
                raise RuntimeError(f"ArcGIS API error: {data['error']}")
            return data
        except (requests.RequestException, RuntimeError):
            if attempt == attempts:
                raise
            time.sleep(2**attempt)


def download_conaset(url=config.CONASET_URL, page_size=2000):
    """Download the full crash layer, moving forward by the FID identifier."""
    records = []
    last_fid = -1
    with requests.Session() as session:
        total = query_conaset(session, url, where="1=1", returnCountOnly="true")["count"]
        while True:
            data = query_conaset(
                session,
                url,
                where=f"FID > {last_fid}",
                outFields="*",
                returnGeometry="false",
                orderByFields="FID",
                resultRecordCount=page_size,
            )
            page = [feature["attributes"] for feature in data["features"]]
            if not page:
                break
            records.extend(page)
            last_fid = page[-1]["FID"]

    if len(records) != total:
        raise RuntimeError(f"Incomplete download: {len(records)} of {total} records")
    return pd.DataFrame(records)


def latest_overture_release():
    """Overture removes old releases, so the current one is looked up."""
    response = requests.get(config.OVERTURE_CATALOG_URL, timeout=60)
    response.raise_for_status()
    return response.json()["latest"]


def download_road_network(release):
    """Get the main roads inside the study area with SQL."""
    import duckdb

    classes = ", ".join(f"'{c}'" for c in config.ROAD_CLASSES)
    query = f"""
        SELECT id, class AS road_class, ST_AsText(geometry) AS wkt
        FROM read_parquet(
            's3://overturemaps-us-west-2/release/{release}/theme=transportation/type=segment/*.parquet'
        )
        WHERE bbox.xmin > {config.LON_MIN} AND bbox.xmax < {config.LON_MAX}
          AND bbox.ymin > {config.LAT_MIN} AND bbox.ymax < {config.LAT_MAX}
          AND subtype = 'road'
          AND class IN ({classes})
        ORDER BY id
    """
    with duckdb.connect() as connection:
        for extension in ("httpfs", "spatial"):
            connection.execute(f"INSTALL {extension}")
            connection.execute(f"LOAD {extension}")
        connection.execute("SET s3_region='us-west-2'")
        return connection.execute(query).df()
