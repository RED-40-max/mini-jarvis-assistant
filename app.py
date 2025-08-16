"""
Main application entry point for Mini Jarvis
Can run GUI or command-line interface
"""

import sys
import argparse
from core.assistant import MiniJarvis
from ui.gui import MiniJarvisGUI

def run_cli():
    """Run Mini Jarvis in command-line mode"""
    print("🤖 Mini Jarvis - Command Line Mode")
    print("=" * 40)
    
    # Initialize assistant
    assistant = MiniJarvis()
    
    # Set up CLI callbacks
    def status_callback(status):
        print(f"Status: {status}")
    
    def response_callback(response):
        print(f"Response: {response}")
    
    def site_selection_callback(title, site_options):
        print(f"\nSite selection needed for: {title}")
        print("Available sites:")
        for i, (site, display_name) in enumerate(site_options, 1):
            print(f"  {i}. {display_name} ({site})")
        
        while True:
            try:
                choice = input("\nEnter site number (or 'cancel'): ").strip()
                if choice.lower() == 'cancel':
                    assistant.cancel_site_selection()
                    break
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(site_options):
                    selected_site = site_options[choice_num - 1][0]
                    assistant.select_site(selected_site)
                    break
                else:
                    print("Invalid choice. Please enter a valid number.")
            except ValueError:
                print("Invalid input. Please enter a number or 'cancel'.")
            except KeyboardInterrupt:
                print("\nCanceling...")
                assistant.cancel_site_selection()
                break
    
    assistant.set_callbacks(
        status_callback=status_callback,
        response_callback=response_callback,
        site_selection_callback=site_selection_callback
    )
    
    # Start assistant
    assistant.start()
    
    print("\nMini Jarvis is ready! Type commands or press Ctrl+C to exit.")
    print("Available commands:")
    print("  - 'play [title]' - Search and play media")
    print("  - 'open youtube' - Open YouTube")
    print("  - 'what time is it' - Get current time")
    print("  - 'tell me a joke' - Hear a joke")
    print("  - 'what's the weather' - Check weather")
    print("  - 'help' - Show all commands")
    print("  - 'quit' or 'exit' - Exit the program")
    
    try:
        while True:
            try:
                command = input("\n🎤 Command: ").strip()
                
                if command.lower() in ['quit', 'exit', 'bye']:
                    break
                
                if command:
                    print(f"Processing: {command}")
                    # Simulate voice command
                    assistant._on_voice_command(command)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except EOFError:
                print("\nExiting...")
                break
    
    finally:
        assistant.stop()
        print("Mini Jarvis stopped. Goodbye!")

def run_gui():
    """Run Mini Jarvis in GUI mode"""
    try:
        app = MiniJarvisGUI()
        app.run()
    except Exception as e:
        print(f"GUI Error: {e}")
        print("Falling back to command-line mode...")
        run_cli()

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Mini Jarvis Voice Assistant")
    parser.add_argument(
        '--cli', 
        action='store_true', 
        help='Run in command-line mode instead of GUI'
    )
    parser.add_argument(
        '--version', 
        action='version', 
        version='Mini Jarvis v1.0.0'
    )
    
    args = parser.parse_args()
    
    try:
        if args.cli:
            run_cli()
        else:
            run_gui()
    except KeyboardInterrupt:
        print("\nInterrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
