import asyncio
from aiohttp import web


async def get_customer(request):
    customer_id = int(request.match_info["customer_id"])
    # Simulate a slow API response without blocking the event loop.
    await asyncio.sleep(0.2)
    return web.json_response({
        "id": customer_id,
        "name": f"Customer {customer_id}"
    })


def create_app():
    app = web.Application()
    app.router.add_get("/customers/{customer_id}", get_customer)
    return app
