import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.config import API_TOKEN

@pytest.mark.asyncio
async def test_get_products():
    """
    Test the GET /products/ endpoint to ensure:
    1. The request is successful (status 200)
    2. The response returns a list of products
    """

    # Create a transport that runs requests directly against our FastAPI app
    transport = ASGITransport(app=app)

    # Use the transport with AsyncClient
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get(
            "/products/",
            headers={"x-api-token": str(API_TOKEN)}
        )

    # Assert the request succeeded
    assert response.status_code == 200

    # Assert the response is a list
    assert isinstance(response.json(), list)