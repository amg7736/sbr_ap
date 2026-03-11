from pydantic import BaseModel


class Request(BaseModel):
    utm_source: str | None = None
    utm_medium: str | None = None
    utm_campaign: str | None = None
    utm_adcontent: str | None = None
    utm_keyword: str | None = None
    device_category: str | None = None
    device_os: str | None = None
    device_brand: str | None = None
    device_screen_resolution: str | None = None
    device_browser: str | None = None
    geo_country: str | None = None
    geo_city: str | None = None
