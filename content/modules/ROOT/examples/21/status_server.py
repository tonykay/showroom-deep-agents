import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Infrastructure Status Checker")


@mcp.tool()
async def check_service_status(service: str) -> str:
    """Check the operational status of an infrastructure service.

    Args:
        service: The service to check. One of: github, aws-s3,
                 letsencrypt, cloudflare, pypi
    """
    # Map service names to their status page URLs
    status_urls = {
        "github": "https://www.githubstatus.com/api/v2/status.json",
        "aws-s3": "https://health.aws.amazon.com/health/status",
        "letsencrypt": "https://letsencrypt.status.io/1.0/status/55957a99e800baa4470002da",
        "cloudflare": "https://www.cloudflarestatus.com/api/v2/status.json",
        "pypi": "https://status.python.org/api/v2/status.json",
    }

    if service not in status_urls:
        return f"Unknown service: {service}. Available: {', '.join(status_urls.keys())}"

    url = status_urls[service]

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)

            if response.status_code == 200:
                try:
                    data = response.json()
                    # Atlassian Statuspage format (GitHub, Cloudflare, PyPI)
                    if "status" in data and "indicator" in data["status"]:
                        indicator = data["status"]["indicator"]
                        description = data["status"]["description"]
                        return f"{service}: {indicator.upper()} — {description}"
                except Exception:
                    pass

                # If we can't parse, at least report reachable
                return f"{service}: REACHABLE (HTTP {response.status_code})"
            else:
                return f"{service}: WARNING — status page returned HTTP {response.status_code}"

    except httpx.TimeoutException:
        return f"{service}: UNREACHABLE — connection timed out"
    except httpx.ConnectError:
        return f"{service}: UNREACHABLE — connection failed"
    except Exception as e:
        return f"{service}: ERROR — {str(e)}"


@mcp.tool()
async def check_all_services() -> str:
    """Check the status of all monitored infrastructure services at once."""
    services = ["github", "aws-s3", "letsencrypt", "cloudflare", "pypi"]
    results = []
    for service in services:
        result = await check_service_status(service)
        results.append(result)
    return "\n".join(results)


@mcp.tool()
def list_monitored_services() -> str:
    """List all available services that can be status-checked."""
    services = {
        "github": "GitHub — code hosting and CI/CD",
        "aws-s3": "AWS S3 — object storage",
        "letsencrypt": "Let's Encrypt — TLS certificate authority",
        "cloudflare": "Cloudflare — CDN and DNS",
        "pypi": "PyPI — Python package index",
    }
    return "\n".join(f"- {name}: {desc}" for name, desc in services.items())


if __name__ == "__main__":
    mcp.run(transport="stdio")
