"""
Build script for creating standalone executable
"""
import os
import sys
import shutil
from pathlib import Path

def clean_build():
    """Clean previous build artifacts"""
    print("🧹 Cleaning previous builds...")
    
    dirs_to_remove = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"   Removed {dir_name}/")
    
    # Remove .spec files
    for spec_file in Path('.').glob('*.spec'):
        spec_file.unlink()
        print(f"   Removed {spec_file}")
    
    print("✅ Clean complete!\n")

def build_executable():
    """Build standalone executable with PyInstaller"""
    print("🔨 Building executable...")
    print("   This may take a few minutes...\n")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--name=WeatherDashboard',
        '--onefile',
        '--windowed',
        '--icon=assets/app_icon.ico' if os.path.exists('assets/app_icon.ico') else '',
        '--add-data=.env.example;.',
        '--hidden-import=PIL._tkinter_finder',
        '--collect-all=customtkinter',
        '--collect-all=matplotlib',
        'main.py'
    ]
    
    # Remove empty icon parameter if no icon exists
    cmd = [arg for arg in cmd if arg]
    
    # Run PyInstaller
    result = os.system(' '.join(cmd))
    
    if result == 0:
        print("\n✅ Build successful!")
        print(f"   Executable location: dist/WeatherDashboard.exe")
    else:
        print("\n❌ Build failed!")
        sys.exit(1)

def create_release_package():
    """Create release package with necessary files"""
    print("\n📦 Creating release package...")
    
    release_dir = Path('release')
    release_dir.mkdir(exist_ok=True)
    
    # Copy executable
    if os.path.exists('dist/WeatherDashboard.exe'):
        shutil.copy('dist/WeatherDashboard.exe', release_dir)
        print("   ✓ Copied executable")
    
    # Copy necessary files
    files_to_copy = [
        'README.md',
        '.env.example',
        'requirements.txt'
    ]
    
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy(file, release_dir)
            print(f"   ✓ Copied {file}")
    
    # Create data directory
    (release_dir / 'data').mkdir(exist_ok=True)
    print("   ✓ Created data directory")
    
    print(f"\n✅ Release package created in: {release_dir}/")
    print("\n📋 Package contents:")
    for item in release_dir.iterdir():
        print(f"   - {item.name}")

def main():
    """Main build process"""
    print("=" * 60)
    print("  Weather Dashboard - Build Script")
    print("=" * 60)
    print()
    
    # Check if PyInstaller is installed
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller not found!")
        print("   Install it with: pip install pyinstaller")
        sys.exit(1)
    
    # Build process
    clean_build()
    build_executable()
    create_release_package()
    
    print("\n" + "=" * 60)
    print("  Build Complete! 🎉")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Test the executable in release/WeatherDashboard.exe")
    print("2. Copy your .env file to the release folder")
    print("3. Distribute the release folder to users")
    print()

if __name__ == "__main__":
    main()
