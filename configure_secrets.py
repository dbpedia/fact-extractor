#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Interactive setup script to configure API credentials for fact-extractor.
This script prompts users for their API keys and creates lib/secrets.py
"""

import os
import sys


def get_user_input(prompt, default=None):
    """Get user input with optional default value"""
    if default:
        user_prompt = f"{prompt} [{default}]: "
    else:
        user_prompt = f"{prompt}: "
    
    value = input(user_prompt).strip()
    return value if value else default


def configure_secrets():
    """Interactive configuration of API credentials"""
    
    print("\n" + "="*70)
    print("Fact Extractor API Configuration Setup")
    print("="*70 + "\n")
    
    print("This script will help you configure API credentials for entity linking.")
    print("You need credentials from at least ONE of these services:\n")
    
    print("1. The Wiki Machine (TWM)")
    print("   Contact: giuliano@fbk.eu\n")
    
    print("2. Dandelion API")
    print("   Sign up at: https://dandelion.eu/accounts/register/\n")
    
    # The Wiki Machine Configuration
    print("-" * 70)
    print("The Wiki Machine (TWM) Configuration")
    print("-" * 70)
    print("Leave blank if you don't have TWM credentials (optional)\n")
    
    twm_url = get_user_input("Enter TWM service URL")
    twm_appid = get_user_input("Enter TWM app ID")
    twm_appkey = get_user_input("Enter TWM app key")
    
    # Dandelion Configuration
    print("\n" + "-" * 70)
    print("Dandelion API Configuration")
    print("-" * 70)
    print("Leave blank if you don't have Dandelion credentials (optional)\n")
    
    nex_appid = get_user_input("Enter Dandelion app ID")
    nex_appkey = get_user_input("Enter Dandelion app key")
    
    # Validate at least one service is configured
    if not ((twm_url and twm_appid and twm_appkey) or (nex_appid and nex_appkey)):
        print("\n" + "!"*70)
        print("ERROR: You must configure at least ONE of the services!")
        print("!"*70 + "\n")
        return False
    
    # Generate secrets.py file
    secrets_path = os.path.join(os.path.dirname(__file__), 'lib', 'secrets.py')
    
    secrets_content = '''# -*- coding: utf-8 -*-
"""
API credentials for entity linking services.
IMPORTANT: Keep this file secret and never commit it to version control!
This file is in .gitignore for security reasons.
"""

# For The Wiki Machine
TWM_URL = {twm_url!r}
TWM_APPID = {twm_appid!r}
TWM_APPKEY = {twm_appkey!r}

# For Dandelion API
NEX_URL = 'https://api.dandelion.eu/datatxt/nex/v1'
NEX_APPID = {nex_appid!r}
NEX_APPKEY = {nex_appkey!r}
'''.format(
        twm_url=twm_url,
        twm_appid=twm_appid,
        twm_appkey=twm_appkey,
        nex_appid=nex_appid,
        nex_appkey=nex_appkey
    )
    
    try:
        with open(secrets_path, 'w') as f:
            f.write(secrets_content)
        
        print("\n" + "="*70)
        print("✓ SUCCESS: lib/secrets.py has been created!")
        print("="*70 + "\n")
        print(f"Configuration saved to: {secrets_path}\n")
        
        # Show configured services
        print("Configured services:")
        if twm_url and twm_appid and twm_appkey:
            print("  ✓ The Wiki Machine (TWM)")
        if nex_appid and nex_appkey:
            print("  ✓ Dandelion API (NEX)")
        
        print("\nYou can now run the unsupervised pipeline:")
        print("  $ make unsupervised-run\n")
        
        return True
        
    except IOError as e:
        print("\n" + "!"*70)
        print(f"ERROR: Could not write to {secrets_path}")
        print(f"Details: {e}")
        print("!"*70 + "\n")
        return False


if __name__ == '__main__':
    try:
        success = configure_secrets()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nSetup cancelled.\n")
        sys.exit(1)
