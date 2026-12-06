# -*- coding: utf-8 -*-
"""Configuracion regional dinamica de Guild Glory."""

import os
import requests

REGION_LANG = {
    "ME": "ar",
    "IND": "hi",
    "ID": "id",
    "VN": "vi",
    "TH": "th",
    "BD": "bn",
    "PK": "ur",
    "TW": "zh",
    "RU": "ru",
    "SAC": "es",
    "BR": "pt",
    "NA": "pt",
    "SG": "pt",
    "US": "pt",
}

VALID_REGIONS = set(REGION_LANG)

def get_region_config(region):
    region = str(region or "").upper().strip()
    if region not in VALID_REGIONS:
        raise ValueError(f"Region no admitida: {region}")

    app_version = os.environ.get(
        "FREEFIRE_APP_VERSION", "1.132.9"
    ).strip()

    lang = REGION_LANG.get(region, "en")
    url = (
        "https://version.ggwhitehawk.com/live/ver.php"
        f"?version={app_version}"
        f"&lang={lang}"
        "&device=android&channel=android&appstore=googleplay"
        f"&region={region}"
        "&whitelist_version=1.3.0"
        "&whitelist_sp_version=1.0.0"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    server_url = str(data.get("server_url") or "").strip()
    release_version = str(
        data.get("latest_release_version") or ""
    ).strip()
    client_version = str(data.get("remote_version") or "").strip()

    if not server_url or not release_version or not client_version:
        raise RuntimeError(
            f"Configuracion incompleta para region {region}"
        )

    if not server_url.startswith("https://"):
        raise RuntimeError("Servidor regional HTTPS no valido")

    return {
        "region": region,
        "app_version": app_version,
        "server_url": server_url.rstrip("/"),
        "release_version": release_version,
        "client_version": client_version,
        "gop_url": str(data.get("gop_url") or "").split(";")[0].strip(),
    }
