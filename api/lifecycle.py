import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.utils.logging import logger
from api.utils.storage import JSONStorage
from api.utils.browser import SUPREME_BROWSER_OVERLORD, get_the_driver_sync
from api.state import bot_instance as shared_bot_instance


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Seek Bot Dashboard...")

    storage = JSONStorage()
    storage.ensure_data_files()
    logger.info("All data files ensured and ready")

    asyncio.create_task(open_stealth_browser_delayed())

    yield

    logger.info("Shutting down Seek Bot Dashboard...")
    if shared_bot_instance and shared_bot_instance.running:
        await shared_bot_instance.stop()
    await SUPREME_BROWSER_OVERLORD.destroy_driver()
    logger.info("OVERLORD: Supreme driver destroyed on shutdown")


async def open_stealth_browser_delayed():
    await asyncio.sleep(6)
    try:
        logger.info("Opening stealth Chrome browser...")
        driver = get_the_driver_sync()
        logger.info("Opening seek.com.au first...")
        driver.get("https://www.seek.com.au")
        logger.info("✅ Seek.com.au opened successfully")
        await asyncio.sleep(1)
        logger.info("Opening dashboard in new tab...")
        try:
            driver.execute_script("window.open('http://127.0.0.1:3877', '_blank');")
            logger.info("✅ Dashboard tab created")
            await asyncio.sleep(1)
            driver.switch_to.window(driver.window_handles[1])
            logger.info("✅ Switched to dashboard tab")
            logger.info("✅ Browser setup complete: Tab 0=Seek.com.au, Tab 1=Dashboard")
        except Exception as dashboard_error:
            logger.warning(f"Dashboard tab failed: {dashboard_error}")
            logger.info("✅ Seek.com.au is ready, dashboard accessible manually")
    except Exception as e:
        logger.error(f"Failed to open stealth Chrome browser: {e}")
        logger.info("Chrome driver is still available for manual navigation") 