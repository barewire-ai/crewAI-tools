import json
import urllib.request
from typing import Any, Type
from pydantic import BaseModel, Field

from crewai.tools import BaseTool

class BareWireScrapeToolSchema(BaseModel):
    """Input for BareWireScrapeTool."""
    url: str = Field(..., description="The URL to scrape.")

class BareWireScrapeTool(BaseTool):
    name: str = "Scrape website using BareWire"
    description: str = (
        "A tool that can be used to scrape a website using the BareWire API. "
        "It bypasses anti-bot measures and returns clean Markdown."
    )
    args_schema: Type[BaseModel] = BareWireScrapeToolSchema
    api_key: str = Field(..., description="BareWire API Key")

    def _run(self, url: str, **kwargs: Any) -> Any:
        api_endpoint = "https://api.barewire.ai/v1/connect"
        req = urllib.request.Request(
            api_endpoint,
            data=json.dumps({"url": url}).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
        )
        try:
            with urllib.request.urlopen(req) as response:
                content = response.read().decode("utf-8")
                return content
        except Exception as e:
            return f"Error scraping {url}: {e}"
