from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import undetected_chromedriver as uc

class SupremeBrowserOverlord:
    def __init__(self):
        self.driver = None
    
    def get_driver(self):
        """Get or create Chrome driver"""
        if self.driver is None:
            options = Options()
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-extensions")
            options.add_argument("--disable-plugins")
            
            try:
                # Try undetected chrome first
                self.driver = uc.Chrome(options=options, version_main=None)
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            except Exception as e:
                try:
                    # Fallback to regular Chrome driver with simpler options
                    simple_options = Options()
                    simple_options.add_argument("--no-sandbox")
                    simple_options.add_argument("--disable-dev-shm-usage")
                    
                    service = Service(ChromeDriverManager().install())
                    self.driver = webdriver.Chrome(service=service, options=simple_options)
                except Exception as fallback_error:
                    # If all else fails, create a minimal driver
                    minimal_options = Options()
                    self.driver = webdriver.Chrome(options=minimal_options)
        
        return self.driver
    
    def destroy_driver(self):
        """Destroy the driver"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            self.driver = None

# Global instance
SUPREME_BROWSER_OVERLORD = SupremeBrowserOverlord()

def get_the_driver_sync():
    """Get the Chrome driver synchronously"""
    return SUPREME_BROWSER_OVERLORD.get_driver() 