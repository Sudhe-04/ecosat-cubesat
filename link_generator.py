#!/usr/bin/env python3
"""
EcoSat Link Generator and Project Sharing Tool
Generates various types of links and sharing options for the EcoSat project
"""

import os
import json
import webbrowser
from datetime import datetime

def generate_local_links():
    """Generate local file system links"""
    base_path = os.getcwd()
    
    links = {
        "project_root": f"file:///{base_path.replace(os.sep, '/')}",
        "readme": f"file:///{base_path.replace(os.sep, '/')}/README.md",
        "deployment_summary": f"file:///{base_path.replace(os.sep, '/')}/DEPLOYMENT_SUMMARY.md",
        "technical_docs": f"file:///{base_path.replace(os.sep, '/')}/documentation/technical_documentation.md",
        "mission_requirements": f"file:///{base_path.replace(os.sep, '/')}/mission/requirements.md",
        "hardware_specs": f"file:///{base_path.replace(os.sep, '/')}/hardware/specifications.md",
        "sample_data": f"file:///{base_path.replace(os.sep, '/')}/data/sample_debris_catalog.json"
    }
    
    return links

def generate_github_commands():
    """Generate GitHub setup commands"""
    commands = [
        "# Navigate to project directory",
        f'cd "{os.getcwd()}"',
        "",
        "# Initialize Git repository",
        "git init",
        "",
        "# Add all files",
        "git add .",
        "",
        "# Create initial commit",
        'git commit -m "🛰️ Initial EcoSat CubeSat project deployment"',
        "",
        "# Add GitHub remote (replace 'yourusername' with your GitHub username)",
        "git remote add origin https://github.com/yourusername/ecosat-cubesat.git",
        "",
        "# Push to GitHub",
        "git branch -M main",
        "git push -u origin main",
        "",
        "# Your project will be available at:",
        "# https://github.com/yourusername/ecosat-cubesat"
    ]
    
    return commands

def create_sharing_archive():
    """Create a ZIP archive for easy sharing"""
    import zipfile
    import shutil
    
    archive_name = f"EcoSat-Project-{datetime.now().strftime('%Y%m%d')}.zip"
    
    # Files to include in archive
    important_files = [
        "README.md",
        "DEPLOYMENT_SUMMARY.md", 
        "GETTING_LINKS.md",
        "package.json",
        "requirements.txt",
        "demo.py",
        "deploy.py"
    ]
    
    # Directories to include
    important_dirs = [
        "software",
        "hardware", 
        "mission",
        "data",
        "documentation",
        "research"
    ]
    
    try:
        with zipfile.ZipFile(archive_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Add important files
            for file in important_files:
                if os.path.exists(file):
                    zipf.write(file)
            
            # Add directories
            for dir_name in important_dirs:
                if os.path.exists(dir_name):
                    for root, dirs, files in os.walk(dir_name):
                        for file in files:
                            file_path = os.path.join(root, file)
                            zipf.write(file_path)
        
        return archive_name
    except Exception as e:
        print(f"Error creating archive: {e}")
        return None

def generate_project_links():
    """Generate comprehensive project links and sharing options"""
    
    print("🔗 EcoSat Project Link Generator")
    print("=" * 50)
    
    # Local links
    print("\n📁 LOCAL FILE LINKS:")
    local_links = generate_local_links()
    for name, link in local_links.items():
        print(f"   {name.replace('_', ' ').title()}: {link}")
    
    # GitHub setup
    print(f"\n🌐 GITHUB REPOSITORY SETUP:")
    github_commands = generate_github_commands()
    for cmd in github_commands:
        print(f"   {cmd}")
    
    # Project info
    print(f"\n📊 PROJECT INFORMATION:")
    print(f"   Project Name: EcoSat CubeSat System")
    print(f"   Description: Space Debris Monitoring and Orbital Cleanup")
    print(f"   Location: {os.getcwd()}")
    print(f"   Files Count: {sum(len(files) for _, _, files in os.walk('.'))}")
    print(f"   Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Sharing options
    print(f"\n📤 SHARING OPTIONS:")
    print(f"   1. Create GitHub repository (recommended)")
    print(f"   2. Upload to cloud storage (Google Drive, OneDrive)")
    print(f"   3. Create ZIP archive for email")
    print(f"   4. Set up local web server")
    print(f"   5. Use file sharing services")
    
    # Create archive
    print(f"\n📦 CREATING SHAREABLE ARCHIVE...")
    archive_name = create_sharing_archive()
    if archive_name:
        print(f"   ✅ Archive created: {archive_name}")
        print(f"   📁 Location: {os.path.join(os.getcwd(), archive_name)}")
    else:
        print(f"   ❌ Failed to create archive")
    
    # Sample URLs
    print(f"\n🔗 SAMPLE REPOSITORY URLS:")
    print(f"   GitHub: https://github.com/yourusername/ecosat-cubesat")
    print(f"   GitLab: https://gitlab.com/yourusername/ecosat-cubesat") 
    print(f"   Website: https://yourusername.github.io/ecosat-cubesat")
    
    # Quick commands
    print(f"\n⚡ QUICK ACCESS COMMANDS:")
    print(f"   Clone: git clone https://github.com/yourusername/ecosat-cubesat.git")
    print(f"   Install: pip install -r requirements.txt")
    print(f"   Run: python deploy.py")
    
    return local_links

def create_project_qr_code():
    """Generate QR code for project access (if qrcode package available)"""
    try:
        import qrcode
        
        # Create QR code with project info
        project_url = "https://github.com/yourusername/ecosat-cubesat"
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(project_url)
        qr.make(fit=True)
        
        # Save QR code
        img = qr.make_image(fill_color="black", back_color="white")
        img.save("ecosat_project_qr.png")
        
        print(f"\n📱 QR CODE GENERATED:")
        print(f"   File: ecosat_project_qr.png")
        print(f"   Scan to access: {project_url}")
        
        return True
    except ImportError:
        print(f"\n📱 QR CODE: Install 'qrcode' package to generate QR codes")
        print(f"   Command: pip install qrcode[pil]")
        return False

def open_project_in_browser():
    """Open project README in default browser"""
    readme_path = os.path.join(os.getcwd(), "README.md")
    if os.path.exists(readme_path):
        file_url = f"file:///{readme_path.replace(os.sep, '/')}"
        try:
            webbrowser.open(file_url)
            print(f"\n🌐 OPENED IN BROWSER:")
            print(f"   {file_url}")
            return True
        except Exception as e:
            print(f"   ❌ Could not open browser: {e}")
            return False
    return False

def main():
    """Main function to generate all links and sharing options"""
    
    print("🛰️ EcoSat Project - Link Generator")
    print("=" * 60)
    print("Generating comprehensive sharing links and options...")
    print()
    
    # Generate all links
    links = generate_project_links()
    
    # Try to create QR code
    create_project_qr_code()
    
    # Open in browser
    print(f"\n🌐 OPENING PROJECT IN BROWSER...")
    if open_project_in_browser():
        print("   ✅ Project README opened in default browser")
    else:
        print("   ℹ️  Manually open README.md to view project")
    
    # Save links to file
    print(f"\n💾 SAVING LINKS TO FILE...")
    try:
        with open("PROJECT_LINKS.json", "w") as f:
            json.dump({
                "generated": datetime.now().isoformat(),
                "project": "EcoSat CubeSat System", 
                "local_links": links,
                "github_url": "https://github.com/yourusername/ecosat-cubesat",
                "gitlab_url": "https://gitlab.com/yourusername/ecosat-cubesat",
                "description": "Space Debris Monitoring and Orbital Cleanup"
            }, f, indent=2)
        print("   ✅ Links saved to PROJECT_LINKS.json")
    except Exception as e:
        print(f"   ❌ Could not save links: {e}")
    
    print(f"\n{'='*60}")
    print("🎉 Link generation complete!")
    print("🔗 Your EcoSat project is ready to share with the world!")
    print("🛰️ Advancing Space Sustainability Through Innovation")
    print("="*60)

if __name__ == "__main__":
    main()
