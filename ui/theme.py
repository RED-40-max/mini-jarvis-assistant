"""
Theme module for Mini Jarvis GUI
Provides consistent styling and colors
"""

class Theme:
    """Theme configuration for Mini Jarvis GUI"""
    
    # Color scheme - Terminal/Matrix inspired
    COLORS = {
        'bg_primary': '#0a0a0a',      # Dark background
        'bg_secondary': '#1a1a1a',    # Slightly lighter background
        'bg_accent': '#2a2a2a',       # Accent background
        'text_primary': '#00ff00',     # Bright green text (terminal)
        'text_secondary': '#00cc00',   # Dimmer green text
        'text_muted': '#008800',       # Very dim green text
        'accent_primary': '#00ffff',   # Cyan accent
        'accent_secondary': '#0080ff', # Blue accent
        'warning': '#ff8000',          # Orange warning
        'error': '#ff0000',            # Red error
        'success': '#00ff00',          # Green success
        'border': '#333333',           # Border color
        'button_bg': '#1a1a1a',       # Button background
        'button_hover': '#2a2a2a',    # Button hover
        'button_active': '#3a3a3a',   # Button active
    }
    
    # Font configuration
    FONTS = {
        'title': ('Courier', 16, 'bold'),
        'heading': ('Courier', 14, 'bold'),
        'body': ('Courier', 10, 'normal'),
        'small': ('Courier', 8, 'normal'),
        'mono': ('Courier', 9, 'normal'),
    }
    
    # Layout configuration
    LAYOUT = {
        'padding': 10,
        'margin': 5,
        'border_width': 2,
        'corner_radius': 8,
        'button_height': 30,
        'input_height': 25,
    }
    
    # Animation configuration
    ANIMATION = {
        'listening_pulse_speed': 100,  # milliseconds
        'fade_duration': 300,          # milliseconds
        'slide_duration': 200,         # milliseconds
    }
    
    @classmethod
    def get_color(cls, color_name: str) -> str:
        """Get color by name"""
        return cls.COLORS.get(color_name, cls.COLORS['text_primary'])
    
    @classmethod
    def get_font(cls, font_name: str) -> tuple:
        """Get font by name"""
        return cls.FONTS.get(font_name, cls.FONTS['body'])
    
    @classmethod
    def get_layout(cls, layout_name: str) -> int:
        """Get layout value by name"""
        return cls.LAYOUT.get(layout_name, 0)
    
    @classmethod
    def get_animation(cls, anim_name: str) -> int:
        """Get animation value by name"""
        return cls.ANIMATION.get(anim_name, 0)
    
    # Style configurations for different widgets
    @classmethod
    def get_button_style(cls) -> dict:
        """Get button styling configuration"""
        return {
            'bg': cls.COLORS['button_bg'],
            'fg': cls.COLORS['text_primary'],
            'activebackground': cls.COLORS['button_active'],
            'activeforeground': cls.COLORS['text_primary'],
            'relief': 'raised',
            'borderwidth': cls.LAYOUT['border_width'],
            'font': cls.FONTS['body'],
            'cursor': 'hand2',
        }
    
    @classmethod
    def get_entry_style(cls) -> dict:
        """Get entry widget styling configuration"""
        return {
            'bg': cls.COLORS['bg_secondary'],
            'fg': cls.COLORS['text_primary'],
            'insertbackground': cls.COLORS['text_primary'],
            'relief': 'sunken',
            'borderwidth': cls.LAYOUT['border_width'],
            'font': cls.FONTS['body'],
        }
    
    @classmethod
    def get_label_style(cls) -> dict:
        """Get label widget styling configuration"""
        return {
            'bg': cls.COLORS['bg_primary'],
            'fg': cls.COLORS['text_primary'],
            'font': cls.FONTS['body'],
            'justify': 'left',
        }
    
    @classmethod
    def get_frame_style(cls) -> dict:
        """Get frame widget styling configuration"""
        return {
            'bg': cls.COLORS['bg_primary'],
            'relief': 'flat',
            'borderwidth': 0,
        }
    
    @classmethod
    def get_canvas_style(cls) -> dict:
        """Get canvas widget styling configuration"""
        return {
            'bg': cls.COLORS['bg_primary'],
            'relief': 'flat',
            'borderwidth': 0,
            'highlightthickness': 0,
        }
    
    # CSS-like style strings for tkinter
    @classmethod
    def get_css_style(cls) -> str:
        """Get CSS-like style string for tkinter"""
        return f"""
        * {{
            background-color: {cls.COLORS['bg_primary']};
            color: {cls.COLORS['text_primary']};
            font-family: 'Courier', monospace;
        }}
        
        .button {{
            background-color: {cls.COLORS['button_bg']};
            border: {cls.LAYOUT['border_width']}px solid {cls.COLORS['border']};
            padding: {cls.LAYOUT['padding']}px;
        }}
        
        .button:hover {{
            background-color: {cls.COLORS['button_hover']};
        }}
        
        .entry {{
            background-color: {cls.COLORS['bg_secondary']};
            border: {cls.LAYOUT['border_width']}px solid {cls.COLORS['border']};
            padding: {cls.LAYOUT['padding']}px;
        }}
        """
