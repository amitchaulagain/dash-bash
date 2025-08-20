import asyncio
from datetime import datetime
from api.utils.logging import logger

class SeekBot:
    def __init__(self):
        self.running = False
        self.current_task = "idle"
        self.start_time = None
    
    async def start(self):
        """Start the bot"""
        self.running = True
        self.current_task = "starting"
        self.start_time = datetime.now()
        logger.info("SeekBot started")
        
        # Simulate bot running
        while self.running:
            self.current_task = "searching_jobs"
            await asyncio.sleep(5)
            
            if not self.running:
                break
                
            self.current_task = "applying_to_jobs"
            await asyncio.sleep(5)
    
    async def stop(self):
        """Stop the bot"""
        self.running = False
        self.current_task = "stopping"
        logger.info("SeekBot stopped")
    
    def get_status(self):
        """Get current bot status"""
        return {
            "running": self.running,
            "current_task": self.current_task,
            "timestamp": self.start_time.isoformat() if self.start_time else None
        } 