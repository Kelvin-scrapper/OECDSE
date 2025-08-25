import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os
import logging
from datetime import datetime

class SimpleOECDScraper:
    def __init__(self, download_dir=None, headless=False):
        """
        Simplified OECD Data Scraper with basic Chrome setup
        
        Args:
            download_dir (str): Directory to save downloaded files
            headless (bool): Run in headless mode (no browser window)
        """
        self.download_dir = download_dir or os.path.join(os.getcwd(), "downloads")
        self.headless = headless
        self.setup_logging()
        self.driver = None
        
        # Fallback configuration
        self.fallback_config = {
            'search_term': 'Social expenditure aggregates',
            'countries': [
                'Australia', 'Austria', 'Belgium', 'Canada', 'Chile', 
                'Czech Republic', 'Denmark', 'Estonia', 'Finland', 'France',
                'Germany', 'Greece', 'Hungary', 'Iceland', 'Ireland', 
                'Israel', 'Italy', 'Japan', 'Korea', 'Luxembourg',
                'Mexico', 'Netherlands', 'New Zealand', 'Norway', 'Poland',
                'Portugal', 'Slovak Republic', 'Slovenia', 'Spain', 'Sweden',
                'Switzerland', 'Turkey', 'United Kingdom', 'United States'
            ]
        }
        
    def setup_logging(self):
        """Setup basic logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self):
        """Setup undetected Chrome with minimal configuration"""
        try:
            # Ensure download directory exists
            os.makedirs(self.download_dir, exist_ok=True)
            abs_download_dir = os.path.abspath(self.download_dir)
            
            # Minimal Chrome options
            options = uc.ChromeOptions()
            
            # Add headless mode only if requested
            if self.headless:
                options.add_argument("--headless")
                options.add_argument("--disable-gpu")
                options.add_argument("--window-size=1920,1080")
                self.logger.info("Running in headless mode...")
            
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            
            # Essential download preferences only
            prefs = {
                "download.default_directory": abs_download_dir,
                "download.prompt_for_download": False
            }
            options.add_experimental_option("prefs", prefs)
            
            # Try to initialize Chrome
            mode_text = "headless" if self.headless else "normal"
            self.logger.info(f"Initializing Chrome driver ({mode_text} mode)...")
            self.driver = uc.Chrome(options=options)
            self.wait = WebDriverWait(self.driver, 30)
            
            self.logger.info(f" Chrome driver ready ({mode_text})")
            return True
            
        except Exception as e:
            self.logger.error(f" Chrome setup failed: {e}")
            return False
            
    def navigate_and_wait(self, url):
        """Navigate to URL and wait for page load"""
        try:
            self.logger.info(" Loading OECD Data Explorer...")
            self.driver.get(url)
            
            # Wait for the main interface
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="detoolbar"]'))
            )
            
            self.logger.info(" Page loaded successfully")
            time.sleep(5)  # Extra wait for all components
            return True
            
        except TimeoutException:
            self.logger.error(" Page load timeout")
            return False
        except Exception as e:
            self.logger.error(f" Navigation error: {e}")
            return False
            
    def click_table_view(self):
        """Switch to overview view"""
        try:
            self.logger.info(" Switching to Overview view...")
            
            overview_btn = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="overview-button"]'))
            )
            
            if overview_btn.get_attribute('aria-pressed') != 'true':
                overview_btn.click()
                time.sleep(3)
                self.logger.info(" Overview view activated")
            else:
                self.logger.info(" Overview view already active")
            return True
            
        except Exception as e:
            self.logger.error(f" Overview view error: {e}")
            return False
            
    def expand_time_period(self):
        """Expand time period panel"""
        try:
            self.logger.info(" Expanding time period panel...")
            
            # Wait for any modals/animations to settle
            time.sleep(2)
            
            time_panel = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[aria-controls="PANEL_PERIOD"]'))
            )
            
            if time_panel.get_attribute('aria-expanded') != 'true':
                # Scroll to panel
                self.driver.execute_script("arguments[0].scrollIntoView(true);", time_panel)
                time.sleep(1)
                
                # Try click, fallback to JavaScript
                try:
                    time_panel.click()
                except Exception:
                    self.logger.info("🔧 Using JavaScript click for time panel...")
                    self.driver.execute_script("arguments[0].click();", time_panel)
                    
                time.sleep(3)  # Wait for expansion animation
                self.logger.info(" Time period panel expanded")
            else:
                self.logger.info(" Time period panel already open")
            return True
            
        except Exception as e:
            self.logger.error(f" Time period error: {e}")
            return False
            
    def download_csv(self):
        """Download the CSV file"""
        try:
            self.logger.info("⬇️ Starting download...")
            
            # Wait for any modal backdrop to disappear
            time.sleep(2)
            try:
                self.wait.until(
                    EC.invisibility_of_element_located((By.CSS_SELECTOR, '.MuiBackdrop-root'))
                )
            except TimeoutException:
                self.logger.info("📝 No modal backdrop or still visible, continuing...")
            
            # Try to close any modal with Escape key
            try:
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                time.sleep(1)
            except:
                pass
            
            # Find download button
            download_btn = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="downloads-button"]'))
            )
            
            # Scroll to button
            self.driver.execute_script("arguments[0].scrollIntoView(true);", download_btn)
            time.sleep(1)
            
            # Try normal click first, then JavaScript click
            try:
                download_btn.click()
            except Exception as e:
                self.logger.info("🔧 Normal click failed, using JavaScript click...")
                self.driver.execute_script("arguments[0].click();", download_btn)
            
            self.logger.info("📂 Download menu opened")
            time.sleep(3)
            
            # Find and click CSV link
            csv_link = self.wait.until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Filtered data in tabular text (CSV)"))
            )
            csv_link.click()
            
            self.logger.info(" CSV download started")
            return self.wait_for_file()
            
        except Exception as e:
            self.logger.error(f" Download error: {e}")
            return False
            
    def wait_for_file(self, timeout=30):
        """Wait for download to complete"""
        try:
            self.logger.info("⏳ Waiting for file download...")
            
            initial_files = set(os.listdir(self.download_dir))
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                current_files = set(os.listdir(self.download_dir))
                new_files = current_files - initial_files
                
                csv_files = [f for f in new_files if f.endswith('.csv') and not f.endswith('.crdownload')]
                
                if csv_files:
                    downloaded_file = csv_files[0]
                    full_path = os.path.join(self.download_dir, downloaded_file)
                    self.logger.info(f" Download complete: {downloaded_file}")
                    return full_path
                    
                time.sleep(1)
                
            self.logger.error(" Download timeout")
            return False
            
        except Exception as e:
            self.logger.error(f" File wait error: {e}")
            return False
            
    def fallback_search_method(self):
        """Fallback method: Search for Social expenditure aggregates"""
        try:
            self.logger.info("🔄 Using fallback search method...")
            
            # Navigate to main OECD site
            self.driver.get("https://data-explorer.oecd.org/")
            time.sleep(5)
            
            # Search for Social expenditure aggregates
            search_box = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[type="search"], input[placeholder*="search"]'))
            )
            search_box.clear()
            search_box.send_keys(self.fallback_config['search_term'])
            
            from selenium.webdriver.common.keys import Keys
            search_box.send_keys(Keys.ENTER)
            time.sleep(5)
            
            # Click on the Social expenditure aggregates result
            result_link = self.wait.until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Social expenditure aggregates"))
            )
            result_link.click()
            
            self.logger.info(" Found Social expenditure aggregates dataset")
            time.sleep(5)
            
            return True
            
        except Exception as e:
            self.logger.error(f" Fallback search failed: {e}")
            return False
        """Wait for download to complete"""
        try:
            self.logger.info("⏳ Waiting for file download...")
            
            initial_files = set(os.listdir(self.download_dir))
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                current_files = set(os.listdir(self.download_dir))
                new_files = current_files - initial_files
                
                csv_files = [f for f in new_files if f.endswith('.csv') and not f.endswith('.crdownload')]
                
                if csv_files:
                    downloaded_file = csv_files[0]
                    full_path = os.path.join(self.download_dir, downloaded_file)
                    self.logger.info(f" Download complete: {downloaded_file}")
                    return full_path
                    
                time.sleep(1)
                
            self.logger.error(" Download timeout")
            return False
            
        except Exception as e:
            self.logger.error(f" File wait error: {e}")
            return False
            
    def rename_file(self, filename):
        """Rename file to runbook format"""
        try:
            old_path = os.path.join(self.download_dir, filename)
            
            # Generate new name: OECDSE_DATA_YYYYMMDD.csv
            date_str = datetime.now().strftime("%Y%m%d")
            new_filename = f"OECDSE_DATA_{date_str}.csv"
            new_path = os.path.join(self.download_dir, new_filename)
            
            os.rename(old_path, new_path)
            self.logger.info(f" File renamed: {new_filename}")
            
            return new_path
            
        except Exception as e:
            self.logger.error(f" Rename error: {e}")
            return os.path.join(self.download_dir, filename)
            
    def run(self, url):
        """Run the complete workflow"""
        try:
            self.logger.info("🚀 Starting OECD data extraction...")
            
            # Setup Chrome
            if not self.setup_driver():
                return False
                
            # Navigate to OECD
            if not self.navigate_and_wait(url):
                return False
                
            # Switch to overview view
            if not self.click_table_view():
                return False
                
            # Expand time period
            if not self.expand_time_period():
                return False
                
            # Download data
            result = self.download_csv()
            
            if result:
                self.logger.info(f" SUCCESS! File saved: {result}")
                return result
            else:
                self.logger.error(" Download failed")
                return False
                
        except Exception as e:
            self.logger.error(f" Workflow error: {e}")
            return False
        finally:
            self.cleanup()
            
    def cleanup(self):
        """Clean up resources"""
        try:
            if self.driver:
                self.driver.quit()
                self.logger.info("🧹 Browser closed")
                self.driver = None
                time.sleep(2)
        except Exception as e:
            self.logger.warning(f"⚠️ Cleanup warning (non-critical): {e}")
            # Force cleanup
            try:
                self.driver = None
            except:
                pass

def main():
    """Main execution"""
    
    # OECD URL from the runbook
    OECD_URL = "https://data-explorer.oecd.org/vis?lc=en&tm=Social%20Expenditure&pg=0&snb=142&vw=ov&df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_SOCX_AGG%40DF_SOCX_AGG&df[ag]=OECD.ELS.SPD&df[vs]=1.0&dq=USA%2BGBR%2BTUR%2BCHE%2BSWE%2BESP%2BSVN%2BSVK%2BPRT%2BPOL%2BNOR%2BNZL%2BNLD%2BMEX%2BLUX%2BKOR%2BJPN%2BITA%2BISR%2BIRL%2BISL%2BHUN%2BGRC%2BDEU%2BFRA%2BFIN%2BEST%2BDNK%2BCZE%2BCHL%2BCAN%2BBEL%2BAUT%2BAUS.A..PT_B1GQ%2BXDC.ES10._T._T.&pd=1980%2C2024&to[TIME_PERIOD]=false"
    
    print("=" * 50)
    print("OECD Social Expenditure Data Extractor")
    print("=" * 50)
    
    try:
        # Initialize scraper in normal mode (not headless)
        # To run headless, change to: SimpleOECDScraper(download_dir="./oecd_downloads", headless=True)
        scraper = SimpleOECDScraper(download_dir="./oecd_downloads", headless=True)
        result = scraper.run(OECD_URL)
        
        if result:
            print(f"\n SUCCESS!")
            print(f"📁 File: {result}")
            print(f"📋 Next: Process according to runbook Step 6")
            return True
        else:
            print(f"\n FAILED - Check the log above")
            return False
            
    except Exception as e:
        print(f"\n ERROR: {e}")
        return False

if __name__ == "__main__":
    main()