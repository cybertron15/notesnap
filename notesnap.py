import keyboard
import pyautogui
import numpy as np
from PIL import Image, ImageDraw
import win32clipboard
from io import BytesIO

class ScreenCapture:
    def __init__(self, top_crop_percent=10):
        self.top_crop_percent = top_crop_percent
        self.setup_hotkeys()
        
    def setup_hotkeys(self):
        keyboard.add_hotkey('alt+s', lambda: self.capture_screen(highlight_mouse=True))
        keyboard.add_hotkey('alt+a', lambda: self.capture_screen(highlight_mouse=False))
        
    def capture_screen(self, highlight_mouse=True):
        # Take screenshot
        screenshot = pyautogui.screenshot()
        
        # Convert to numpy array for processing
        img_array = np.array(screenshot)
        
        # Calculate crop dimensions
        height = img_array.shape[0]
        crop_pixels = int(height * (self.top_crop_percent / 100))
        img_array = img_array[crop_pixels:, :]
        
        # Convert back to PIL Image
        img = Image.fromarray(img_array)
        
        if highlight_mouse:
            # Get current mouse position
            x, y = pyautogui.position()
            y -= crop_pixels  # Adjust for cropped top portion
            
            # Draw highlight circle
            draw = ImageDraw.Draw(img)
            circle_radius = 20
            draw.ellipse([x-circle_radius, y-circle_radius, 
                         x+circle_radius, y+circle_radius],
                        outline='red', width=2)
        
        # Save to clipboard
        self.save_to_clipboard(img)
        
    def save_to_clipboard(self, img):
        output = BytesIO()
        img.convert('RGB').save(output, 'BMP')
        data = output.getvalue()[14:]  # Remove header
        output.close()
        
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
        win32clipboard.CloseClipboard()
        
    def run(self):
        print("Screenshot tool running...")
        print("Use Alt+S for screenshot with mouse highlight")
        print("Use Alt+A for regular screenshot")
        print("Press Ctrl+C to exit")
        keyboard.wait('ctrl+c')

if __name__ == "__main__":
    # Initialize with 10% top crop
    capture_tool = ScreenCapture(top_crop_percent=10)
    capture_tool.run()
