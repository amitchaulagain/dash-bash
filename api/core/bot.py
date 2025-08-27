import asyncio
import subprocess
import sys
import os
import signal
from datetime import datetime
from pathlib import Path
from api.utils.logging import logger

class SeekBot:
    def __init__(self):
        self.running = False
        self.current_task = "idle"
        self.start_time = None
        self.platform = "seek"
        self.linkedin_process = None
    
    async def start(self, platform: str = "seek"):
        """Start the bot with specified platform"""
        self.running = True
        self.current_task = "starting"
        self.start_time = datetime.now()
        self.platform = platform
        logger.info(f"SeekBot started for platform: {platform}")
        
        if platform == "linkedin":
            await self._start_linkedin_bot()
        else:
            # Simulate bot running with platform-specific tasks
            while self.running:
                if platform == "seek":
                    self.current_task = "searching_jobs_on_seek"
                elif platform == "indeed":
                    self.current_task = "searching_jobs_on_indeed"
                else:
                    self.current_task = "searching_jobs"
                
                await asyncio.sleep(5)
                
                if not self.running:
                    break
                    
                if platform == "seek":
                    self.current_task = "applying_to_jobs_on_seek"
                elif platform == "indeed":
                    self.current_task = "applying_to_jobs_on_indeed"
                else:
                    self.current_task = "applying_to_jobs"
                
                await asyncio.sleep(5)
    
    async def _start_linkedin_bot(self):
        """Start the LinkedIn Auto Bot"""
        try:
            self.current_task = "starting_linkedin_bot"
            logger.info("Starting LinkedIn Auto Bot...")
            
            # Get the path to the linkedin-auto-bot directory
            current_dir = Path(__file__).parent.parent.parent.parent
            linkedin_bot_dir = current_dir / "linkedin-auto-bot"
            
            if not linkedin_bot_dir.exists():
                raise Exception(f"LinkedIn Auto Bot directory not found at: {linkedin_bot_dir}")
            
            # Change to the linkedin-auto-bot directory
            os.chdir(linkedin_bot_dir)
            
            # Start the LinkedIn bot process
            self.current_task = "running_linkedin_bot"
            logger.info(f"Running LinkedIn bot from: {linkedin_bot_dir}")
            
            # Use subprocess to run the LinkedIn bot with Python 3.13
            # First, try to find Python 3.13
            python_path = None
            try:
                # Try to use pyenv to get Python 3.13
                result = subprocess.run(['pyenv', 'which', 'python3.13'], 
                                      capture_output=True, text=True, check=True)
                python_path = result.stdout.strip()
            except (subprocess.CalledProcessError, FileNotFoundError):
                # Fallback to system Python
                python_path = sys.executable
            
            logger.info(f"Using Python: {python_path}")
            
            self.linkedin_process = subprocess.Popen(
                [python_path, "runAiBot.py"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True,
                preexec_fn=os.setsid  # Create new process group
            )
            
            logger.info(f"LinkedIn bot process started with PID: {self.linkedin_process.pid}")
            
            # Monitor the process
            while self.running and self.linkedin_process.poll() is None:
                self.current_task = "linkedin_bot_running"
                await asyncio.sleep(2)
            
            if self.linkedin_process.poll() is not None:
                logger.info("LinkedIn bot process completed")
                self.current_task = "linkedin_bot_completed"
            else:
                logger.info("LinkedIn bot process stopped by user")
                self.current_task = "linkedin_bot_stopped"
                
        except Exception as e:
            logger.error(f"LinkedIn bot failed to start: {e}")
            self.current_task = "linkedin_bot_error"
            self.running = False
            raise
    
    async def stop(self):
        """Stop the bot"""
        self.running = False
        self.current_task = "stopping"
        
        # If LinkedIn bot is running, terminate it and all child processes
        if self.linkedin_process and self.linkedin_process.poll() is None:
            logger.info("Terminating LinkedIn bot process and all child processes...")
            try:
                # Get the process group ID
                pgid = os.getpgid(self.linkedin_process.pid)
                
                # Terminate the entire process group (includes child processes like browser)
                os.killpg(pgid, signal.SIGTERM)
                
                # Wait a bit for graceful shutdown
                await asyncio.sleep(3)
                
                # Check if processes are still running and force kill if needed
                try:
                    os.killpg(pgid, signal.SIGKILL)
                    logger.info("Force killed LinkedIn bot process group")
                except ProcessLookupError:
                    logger.info("LinkedIn bot process group already terminated")
                
                # Also terminate the main process directly as backup
                try:
                    self.linkedin_process.terminate()
                    await asyncio.sleep(1)
                    if self.linkedin_process.poll() is None:
                        self.linkedin_process.kill()
                except Exception as e:
                    logger.warning(f"Error terminating main process: {e}")
                
                logger.info("LinkedIn bot process and all child processes terminated")
                
            except Exception as e:
                logger.error(f"Error terminating LinkedIn bot: {e}")
                # Fallback: try to kill the main process directly
                try:
                    self.linkedin_process.kill()
                    logger.info("LinkedIn bot process force killed as fallback")
                except Exception as e2:
                    logger.error(f"Fallback kill also failed: {e2}")
        
        # Additional cleanup: kill any remaining Chrome/Chromium processes
        if self.platform == "linkedin":
            await self._cleanup_browser_processes()
        
        logger.info("SeekBot stopped")
    
    async def _cleanup_browser_processes(self):
        """Clean up any remaining browser processes"""
        try:
            # Kill Chrome/Chromium processes that might be left behind
            cleanup_commands = [
                ["pkill", "-f", "chrome"],
                ["pkill", "-f", "chromium"],
                ["pkill", "-f", "chromedriver"],
                ["pkill", "-f", "undetected-chromedriver"]
            ]
            
            for cmd in cleanup_commands:
                try:
                    subprocess.run(cmd, capture_output=True, timeout=5)
                except (subprocess.TimeoutExpired, FileNotFoundError):
                    pass
            
            logger.info("Browser cleanup completed")
        except Exception as e:
            logger.warning(f"Browser cleanup failed: {e}")
    
    def get_status(self):
        """Get current bot status"""
        status = {
            "running": self.running,
            "current_task": self.current_task,
            "timestamp": self.start_time.isoformat() if self.start_time else None,
            "platform": self.platform
        }
        
        # Add LinkedIn-specific status information
        if self.platform == "linkedin" and self.linkedin_process:
            status["linkedin_process_pid"] = self.linkedin_process.pid
            status["linkedin_process_running"] = self.linkedin_process.poll() is None
            if self.linkedin_process.poll() is not None:
                status["linkedin_exit_code"] = self.linkedin_process.returncode
        
        return status 