import aiohttp
import time

class DeribitClient:
    BASE_URL = "https://www.deribit.com/api/v2/public/get_index_price"

    async def get_price(self, index_name: str) -> dict:
        async with aiohttp.ClientSession() as session:
            params = {"index_name": index_name}
            async with session.get(self.BASE_URL, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return {
                        "ticker": index_name,
                        "price": data["result"]["index_price"],
                        "timestamp": int(time.time())
                    }
                raise Exception(f"Failed to fetch price for {index_name}")